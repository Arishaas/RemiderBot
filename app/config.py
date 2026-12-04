import os
from dotenv import load_dotenv

load_dotenv()


def get_env(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise ValueError(f"Переменная окружения {name} не нацдена в .env")
    else:
        return value


BOT_TOKEN: str = get_env("BOT_TOKEN")
DB_PATH: str = get_env("DB_PASSWORD")
PAPA_ID: int = int(get_env("PAPA_ID"))
