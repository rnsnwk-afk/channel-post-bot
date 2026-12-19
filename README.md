<p align="center">
  <a id="top"></a>
  <picture>
    <source media="(max-width: 576px) and (prefers-color-scheme: light)" srcset="docs/readme/compact-light.svg">
    <source media="(max-width: 576px)" srcset="docs/readme/compact.svg">
    <source media="(prefers-color-scheme: light)" srcset="docs/readme/cover-light.svg">
    <img src="docs/readme/cover.svg" alt="Channel Post Bot — Публикации в Telegram" width="100%">
  </picture>
</p>

<p align="center">
  <a href="#start"><img src="docs/readme/start-peach.svg" alt="Запуск" width="112"></a> &nbsp;
  <a href="https://github.com/rnsnwk-afk/channel-post-bot/archive/refs/heads/main.zip"><img src="docs/readme/zip.svg" alt="Скачать ZIP" width="147"></a> &nbsp;
  <a href="https://rnsnwk-afk.github.io/channel-post-bot/"><img src="docs/showcase/site.svg" alt="Обзор" width="115"></a>
</p>

<p align="center"><strong>Постинг в канал: фото и 4 вопроса, бот оформляет и публикует пост</strong></p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/aiogram-3.x-2CA5E0?logo=telegram&logoColor=white" alt="aiogram 3">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-View_and_Reference-lightgrey" alt="View and Reference License"></a>
</p>

<p align="center">
  <a href="#stats">Статистика</a> · <a href="https://github.com/rnsnwk-afk/channel-post-bot/discussions">Обсуждения</a> · <a href="https://github.com/rnsnwk-afk/channel-post-bot/releases">Релизы</a>
</p>

<p align="center">
  <a href="https://rnsnwk-afk.github.io/channel-post-bot/#flow"><picture><source media="(prefers-color-scheme: light)" srcset="docs/showcase/demo-light.svg"><img src="docs/showcase/demo.svg" alt="Фотография → Анкета → Публикация" width="100%"></picture></a>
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

<p align="center">
  <img src="docs/showcase/line.svg" alt="" width="100%">
</p>

<a id="stats"></a>

<details>
<summary><strong>Статистика проекта · языки, коммиты и календарь</strong></summary>

<p align="center">
  <a href="https://github.com/rnsnwk-afk/channel-post-bot/stargazers"><img src="https://img.shields.io/github/stars/rnsnwk-afk/channel-post-bot?style=flat&amp;label=%D0%B7%D0%B2%D1%91%D0%B7%D0%B4%D1%8B&amp;labelColor=202E3D&amp;color=ffad77" alt="Звёзды GitHub"></a>
  <a href="https://github.com/rnsnwk-afk/channel-post-bot/forks"><img src="https://img.shields.io/github/forks/rnsnwk-afk/channel-post-bot?style=flat&amp;label=%D1%84%D0%BE%D1%80%D0%BA%D0%B8&amp;labelColor=202E3D&amp;color=ffad77" alt="Форки GitHub"></a>
  <a href="https://github.com/rnsnwk-afk/channel-post-bot/commits/main/"><img src="https://img.shields.io/github/last-commit/rnsnwk-afk/channel-post-bot/main?style=flat&amp;label=%D0%BA%D0%BE%D0%BC%D0%BC%D0%B8%D1%82&amp;labelColor=202E3D&amp;color=ffad77" alt="Последнее изменение в main"></a>
  <a href="https://github.com/rnsnwk-afk/channel-post-bot/tree/main"><img src="https://img.shields.io/github/repo-size/rnsnwk-afk/channel-post-bot?style=flat&amp;label=%D1%80%D0%B0%D0%B7%D0%BC%D0%B5%D1%80&amp;labelColor=202E3D&amp;color=ffad77" alt="Размер репозитория"></a>
  <a href="https://github.com/rnsnwk-afk/channel-post-bot/releases"><img src="https://img.shields.io/github/downloads/rnsnwk-afk/channel-post-bot/total?style=flat&amp;label=%D0%B7%D0%B0%D0%B3%D1%80%D1%83%D0%B7%D0%BA%D0%B8&amp;labelColor=202E3D&amp;color=ffad77" alt="Загрузки вложений релизов"></a>
  <a href="https://github.com/rnsnwk-afk/channel-post-bot/actions"><img src="https://github.com/rnsnwk-afk/channel-post-bot/actions/workflows/pages/pages-build-deployment/badge.svg" alt="Публикация сайта"></a>
</p>

<p align="center">
  <a href="https://rnsnwk-afk.github.io/channel-post-bot/#stats"><picture><source media="(prefers-color-scheme: light)" srcset="docs/showcase/chart-light.svg"><img src="docs/showcase/chart.svg" alt="6 коммитов в main. Языки проекта — Python, Shell" width="100%"></picture></a>
</p>

<p align="center">
  <a href="https://rnsnwk-afk.github.io/channel-post-bot/#stats"><picture><source media="(prefers-color-scheme: light)" srcset="docs/showcase/grid-light.svg"><img src="docs/showcase/grid.svg" alt="Календарь активности. Активных дней — 2, рекорд подряд — 1" width="100%"></picture></a>
</p>

<p align="center">
  <a href="https://rnsnwk-afk.github.io/channel-post-bot/#stats"><picture><source media="(prefers-color-scheme: light)" srcset="docs/showcase/events-light.svg"><img src="docs/showcase/events.svg" alt="Коммиты за последние 30 дней — 6" width="100%"></picture></a>
</p>

<p align="center">
  <a href="https://github.com/rnsnwk-afk/channel-post-bot/tree/main"><picture><source media="(prefers-color-scheme: light)" srcset="docs/showcase/terminal-light.svg"><img src="docs/showcase/terminal.svg" alt="Клонировать channel-post-bot через Git" width="100%"></picture></a>
</p>

Данные на 19 декабря 2026 г. Учтены коммиты в [основной ветке](https://github.com/rnsnwk-afk/channel-post-bot/commits/main/). Доли языков рассчитаны по объёму кода в GitHub Linguist.

<p align="center">
  <a href="https://rnsnwk-afk.github.io/channel-post-bot/#stats">Статистика на сайте</a> · <a href="https://github.com/rnsnwk-afk/channel-post-bot/activity">Активность</a> · <a href="https://github.com/rnsnwk-afk/channel-post-bot/actions">Сборки</a> · <a href="https://github.com/rnsnwk-afk/channel-post-bot/releases">Релизы</a>
</p>

</details>

<p align="center">
  <a href="https://rnsnwk-afk.github.io/rnsnwk-afk/"><picture><source media="(prefers-color-scheme: light)" srcset="docs/showcase/chase-light.svg"><img src="docs/showcase/chase.svg" alt="Все проекты severom" width="100%"></picture></a>
</p>

<p align="center">
  <a href="https://github.com/rnsnwk-afk/channel-post-bot/discussions"><img src="docs/showcase/discuss.svg" alt="Обсудить" width="133"></a> &nbsp; <a href="https://github.com/rnsnwk-afk/channel-post-bot/releases/tag/showcase-2026.12"><img src="docs/showcase/assets.svg" alt="Оформление" width="161"></a>
</p>

<p align="center">
  <a href="https://rnsnwk-afk.github.io/rnsnwk-afk/">Портфолио</a> · <a href="https://github.com/rnsnwk-afk/channel-post-bot/releases">Релизы</a> · <a href="LICENSE">Лицензия</a> · <a href="docs/showcase/README.md">Об оформлении</a>
</p>

<p align="center">
  <a href="#top"><picture><source media="(prefers-color-scheme: light)" srcset="docs/showcase/footer-light.svg"><img src="docs/showcase/footer.svg" alt="Наверх" width="100%"></picture></a>
</p>
