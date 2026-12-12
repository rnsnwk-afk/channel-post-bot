"""Настройки бота. Читаются из .env рядом с этим файлом."""

import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent


def _load_env(path: Path) -> None:
    if not path.exists():
        return
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


_load_env(BASE_DIR / ".env")

BOT_TOKEN = os.getenv("BOT_TOKEN", "")

# @username канала или числовой id вида -1001234567890
CHANNEL_ID: str | int = os.getenv("CHANNEL_ID", "")
if isinstance(CHANNEL_ID, str) and CHANNEL_ID.lstrip("-").isdigit():
    CHANNEL_ID = int(CHANNEL_ID)

# Кто может постить. Пусто = разрешено всем.
ADMINS = {
    int(x) for x in os.getenv("ADMINS", "").replace(";", ",").split(",") if x.strip().isdigit()
}

# Сколько секунд ждём остальные фото альбома
ALBUM_DELAY = float(os.getenv("ALBUM_DELAY", "1.0"))


def check() -> None:
    if not BOT_TOKEN:
        raise SystemExit("BOT_TOKEN не задан — заполни .env (см. .env.example)")
    if not CHANNEL_ID:
        raise SystemExit("CHANNEL_ID не задан — заполни .env (см. .env.example)")
