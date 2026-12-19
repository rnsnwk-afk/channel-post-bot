<p align="center">
  <picture>
    <source media="(max-width: 576px)" srcset="docs/readme/compact.svg">
    <img src="docs/readme/cover.svg" width="100%" alt="Channel Post Bot — Публикации в Telegram">
  </picture>
</p>

<p align="center">
  <a href="#start"><img src="docs/readme/start-peach.svg" alt="Запуск" width="112"></a> &nbsp;
  <a href="https://github.com/rnsnwk-afk/channel-post-bot/archive/refs/heads/main.zip"><img src="docs/readme/zip.svg" alt="Скачать ZIP" width="147"></a>
</p>

<p align="center"><strong>Постинг в канал: фото и 4 вопроса, бот оформляет и публикует пост</strong></p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/aiogram-3.x-2CA5E0?logo=telegram&logoColor=white" alt="aiogram 3">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-View_and_Reference-lightgrey" alt="View and Reference License"></a>
</p>

## <a><img src="docs/readme/post.svg" width="35" alt="" align="absmiddle"></a>О проекте

Бот-постер в Telegram-канал. Присылаешь фото → отвечаешь на 4 вопроса → бот публикует пост.

## <a><img src="docs/readme/star.svg" width="35" alt="" align="absmiddle"></a>Что делает

1. Ты присылаешь фото (одно или альбомом до 10 штук)
2. Бот спрашивает по очереди:
   - **Страна**
   - **Телеграм** (`@username` или ссылка — станет кликабельной)
   - **Цена**
   - **Доп. инфо** (можно пропустить, отправив `-`)
3. Показывает превью поста прямо в чате
4. По кнопке **✅ Опубликовать** отправляет пост в канал

## <a><img src="docs/readme/post.svg" width="35" alt="" align="absmiddle"></a>Вид поста

```
🌍 Страна: Германия
✈️ Телеграм: @seller
💰 Цена: 250$

📝 Доставка 3 дня, торг уместен
```

## <a><img src="docs/readme/gear.svg" width="35" alt="" align="absmiddle"></a>Настройка

1. Создай бота у [@BotFather](https://t.me/BotFather), забери токен
2. Добавь бота **администратором** канала с правом публикации сообщений
3. Заполни `.env`:

```
BOT_TOKEN=твой_токен
CHANNEL_ID=@имя_канала     # или -1001234567890
ADMINS=123456789           # твой id, чтобы постить мог только ты (пусто = все)
```

Свой id и id канала можно узнать командой `/id` (в канале — если бот там админ).

<a id="start"></a>

## <a><img src="docs/readme/terminal.svg" width="35" alt="" align="absmiddle"></a>Запуск

```bash
./run.sh
```

или

```bash
pip install -r requirements.txt
python3 main.py
```

Фоном:

```bash
nohup ./run.sh > bot.log 2>&1 &
```

## <a><img src="docs/readme/chat.svg" width="35" alt="" align="absmiddle"></a>Команды

| Команда   | Что делает                       |
|-----------|----------------------------------|
| `/start`  | приветствие, ждёт фото           |
| `/new`    | начать новый пост                |
| `/cancel` | сбросить текущий черновик        |
| `/id`     | показать chat_id и твой user_id  |

## <a><img src="docs/readme/folder.svg" width="35" alt="" align="absmiddle"></a>Файлы

- `main.py` — вся логика бота
- `config.py` — чтение `.env`
- `.env` — токен и настройки (в git не попадает)

---

<p align="center">
  <a href="https://t.me/cunemu"><img src="docs/readme/dm-peach.svg" alt="Написать в Telegram" width="222"></a>
</p>

[Портфолио severom](https://github.com/rnsnwk-afk) · [Лицензия](LICENSE)
