"""Бот-постер: присылаешь фото + данные -> бот публикует пост в канал.

Данные поста: страна, телеграм, цена, доп. инфо.
"""

import asyncio
import html
import logging
import re

from aiogram import Bot, Dispatcher, F, Router
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import Command, CommandStart, StateFilter
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.types import (
    CallbackQuery,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    InputMediaPhoto,
    Message,
)

import config

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s: %(message)s",
)
log = logging.getLogger("postbot")

router = Router()

SKIP = {"-", "нет", "пропустить", "skip", "."}


class Draft(StatesGroup):
    photos = State()
    country = State()
    telegram = State()
    price = State()
    extra = State()
    confirm = State()


# ---------------------------------------------------------------- клавиатуры

CONFIRM_KB = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="✅ Опубликовать", callback_data="publish")],
        [InlineKeyboardButton(text="✏️ Заполнить заново", callback_data="redo")],
        [InlineKeyboardButton(text="❌ Отмена", callback_data="cancel")],
    ]
)


# ------------------------------------------------------------------- текст


def format_telegram(value: str) -> str:
    """@user / t.me/user / ссылка -> кликабельная ссылка."""
    value = value.strip()
    if value.startswith(("http://", "https://")):
        return f'<a href="{html.escape(value, quote=True)}">{html.escape(value)}</a>'
    username = re.sub(r"^(?:@|(?:https?://)?t\.me/)", "", value).strip()
    if re.fullmatch(r"[A-Za-z0-9_]{4,32}", username):
        return f'<a href="https://t.me/{username}">@{username}</a>'
    return html.escape(value)


def build_caption(data: dict) -> str:
    lines = [
        f"🌍 <b>Страна:</b> {html.escape(data['country'])}",
        f"✈️ <b>Телеграм:</b> {format_telegram(data['telegram'])}",
        f"💰 <b>Цена:</b> {html.escape(data['price'])}",
    ]
    extra = data.get("extra")
    if extra:
        lines.append("")
        lines.append(f"📝 {html.escape(extra)}")
    return "\n".join(lines)


def allowed(user_id: int) -> bool:
    return not config.ADMINS or user_id in config.ADMINS


# ------------------------------------------------------------------ команды


@router.message(CommandStart())
async def cmd_start(message: Message, state: FSMContext) -> None:
    if not allowed(message.from_user.id):
        await message.answer(f"Нет доступа. Твой id: <code>{message.from_user.id}</code>")
        return
    await state.clear()
    await state.set_state(Draft.photos)
    await message.answer(
        "Привет! Я публикую посты в канал.\n\n"
        "1. Пришли фото (можно альбомом до 10 штук)\n"
        "2. Отвечу вопросами: страна → телеграм → цена → доп. инфо\n"
        "3. Покажу превью и опубликую по кнопке\n\n"
        "📸 Жду фото.\n"
        "/cancel — отменить, /new — начать заново"
    )


@router.message(Command("new"))
async def cmd_new(message: Message, state: FSMContext) -> None:
    if not allowed(message.from_user.id):
        return
    await state.clear()
    await state.set_state(Draft.photos)
    await message.answer("📸 Жду фото для нового поста.")


@router.message(Command("cancel"))
async def cmd_cancel(message: Message, state: FSMContext) -> None:
    await state.clear()
    await state.set_state(Draft.photos)
    await message.answer("Отменил. 📸 Пришли фото, когда будешь готов.")


@router.message(Command("id"))
async def cmd_id(message: Message) -> None:
    await message.answer(
        f"chat_id: <code>{message.chat.id}</code>\n"
        f"твой id: <code>{message.from_user.id if message.from_user else '?'}</code>"
    )


# -------------------------------------------------------------------- фото

_albums: dict[str, list[str]] = {}
_album_tasks: dict[str, asyncio.Task] = {}


async def ask_country(message: Message, state: FSMContext, photos: list[str]) -> None:
    await state.update_data(photos=photos)
    await state.set_state(Draft.country)
    n = len(photos)
    await message.answer(f"Принял {n} фото.\n\n🌍 Страна?")


async def _flush_album(media_group_id: str, message: Message, state: FSMContext) -> None:
    try:
        await asyncio.sleep(config.ALBUM_DELAY)
        photos = _albums.pop(media_group_id, [])
        _album_tasks.pop(media_group_id, None)
        if photos:
            await ask_country(message, state, photos)
    except asyncio.CancelledError:
        pass


@router.message(StateFilter(Draft.photos, None), F.photo)
async def on_photo(message: Message, state: FSMContext) -> None:
    if not allowed(message.from_user.id):
        await message.answer(f"Нет доступа. Твой id: <code>{message.from_user.id}</code>")
        return

    file_id = message.photo[-1].file_id
    mgid = message.media_group_id

    if not mgid:
        await ask_country(message, state, [file_id])
        return

    _albums.setdefault(mgid, []).append(file_id)
    task = _album_tasks.get(mgid)
    if task:
        task.cancel()
    _album_tasks[mgid] = asyncio.create_task(_flush_album(mgid, message, state))


@router.message(StateFilter(Draft.photos, None))
async def need_photo(message: Message, state: FSMContext) -> None:
    if not allowed(message.from_user.id):
        return
    await state.set_state(Draft.photos)
    await message.answer("📸 Сначала пришли фото.")


# ------------------------------------------------------------------ анкета


@router.message(Draft.country, F.text)
async def on_country(message: Message, state: FSMContext) -> None:
    await state.update_data(country=message.text.strip())
    await state.set_state(Draft.telegram)
    await message.answer("✈️ Телеграм? (@username или ссылка)")


@router.message(Draft.telegram, F.text)
async def on_telegram(message: Message, state: FSMContext) -> None:
    await state.update_data(telegram=message.text.strip())
    await state.set_state(Draft.price)
    await message.answer("💰 Цена?")


@router.message(Draft.price, F.text)
async def on_price(message: Message, state: FSMContext) -> None:
    await state.update_data(price=message.text.strip())
    await state.set_state(Draft.extra)
    await message.answer("📝 Доп. инфо? (или «-», если не нужно)")


@router.message(Draft.extra, F.text)
async def on_extra(message: Message, state: FSMContext) -> None:
    text = message.text.strip()
    await state.update_data(extra="" if text.lower() in SKIP else text)
    await show_preview(message, state)


@router.message(StateFilter(Draft.country, Draft.telegram, Draft.price, Draft.extra))
async def need_text(message: Message) -> None:
    await message.answer("Нужен текст. Напиши ответ сообщением или /cancel.")


# ----------------------------------------------------------------- превью


async def send_post(bot: Bot, chat_id: int | str, data: dict):
    caption = build_caption(data)
    photos: list[str] = data["photos"]
    if len(photos) == 1:
        return await bot.send_photo(chat_id, photos[0], caption=caption)
    media = [InputMediaPhoto(media=photos[0], caption=caption, parse_mode=ParseMode.HTML)]
    media += [InputMediaPhoto(media=p) for p in photos[1:10]]
    return await bot.send_media_group(chat_id, media)


async def show_preview(message: Message, state: FSMContext) -> None:
    data = await state.get_data()
    await state.set_state(Draft.confirm)
    await message.answer("👀 Превью поста:")
    await send_post(message.bot, message.chat.id, data)
    await message.answer("Публикуем?", reply_markup=CONFIRM_KB)


@router.callback_query(Draft.confirm, F.data == "publish")
async def cb_publish(call: CallbackQuery, state: FSMContext) -> None:
    if not allowed(call.from_user.id):
        await call.answer("Нет доступа", show_alert=True)
        return
    data = await state.get_data()
    await call.message.edit_reply_markup(reply_markup=None)
    try:
        await send_post(call.bot, config.CHANNEL_ID, data)
    except Exception as e:  # noqa: BLE001
        log.exception("не удалось опубликовать")
        await call.message.answer(f"❌ Ошибка публикации: <code>{html.escape(str(e))}</code>")
        await call.answer()
        return
    await call.message.answer("✅ Опубликовано в канал.\n\n📸 Пришли фото для следующего поста.")
    await state.clear()
    await state.set_state(Draft.photos)
    await call.answer("Готово")


@router.callback_query(Draft.confirm, F.data == "redo")
async def cb_redo(call: CallbackQuery, state: FSMContext) -> None:
    data = await state.get_data()
    await call.message.edit_reply_markup(reply_markup=None)
    await state.set_data({"photos": data.get("photos", [])})
    await state.set_state(Draft.country)
    await call.message.answer("🌍 Страна?")
    await call.answer()


@router.callback_query(Draft.confirm, F.data == "cancel")
async def cb_cancel(call: CallbackQuery, state: FSMContext) -> None:
    await call.message.edit_reply_markup(reply_markup=None)
    await state.clear()
    await state.set_state(Draft.photos)
    await call.message.answer("❌ Отменено. 📸 Пришли фото для нового поста.")
    await call.answer()


@router.callback_query(F.data.in_({"publish", "redo", "cancel"}))
async def cb_stale(call: CallbackQuery) -> None:
    await call.answer("Черновик устарел, начни заново: /new", show_alert=True)


# -------------------------------------------------------------------- запуск


async def main() -> None:
    config.check()
    bot = Bot(
        token=config.BOT_TOKEN,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML),
    )
    dp = Dispatcher(storage=MemoryStorage())
    dp.include_router(router)

    me = await bot.get_me()
    log.info("бот @%s запущен, канал: %s", me.username, config.CHANNEL_ID)
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except (KeyboardInterrupt, SystemExit) as e:
        if str(e):
            print(e)
