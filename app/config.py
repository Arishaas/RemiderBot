from __future__ import annotations
from dataclasses import dataclass

import os
from dotenv import load_dotenv


class ConfigError(RuntimeError):
    pass


def _require(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise ConfigError(f"{name} not see in env.")
    return value


@dataclass(frozen=True, slots=True)
class Config:
    bot_token: str
    db_password: str
    papa_id: int
    timezone: str = "Europe/Moscow"


def load_config(env_file: str | None = ".env") -> Config:
    load_dotenv(env_file)
    try:
        papa_id = int(_require("PAPA_ID"))
    except ValueError:
        raise ConfigError("PAPA_ID должен быть числом") from None

    return Config(
        bot_token=os.getenv("BOT_TOKEN"),
        db_password=os.getenv("DB_PASSWORD", "sqlite+aiosqlite:///holidays.db"),
        papa_id=papa_id,
        timezone=os.getenv("TZ_NAME", "Europe/Moscow")
    )
