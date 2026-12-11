# === Stage 43: Настройки из окружения ===
# Project: DanceStudio
import os
from typing import Optional


PROJECT_PREFIX = "DANCE_STUDIO"


def get_project_var(name: str, default: str = "") -> str:
    value = os.getenv(f"{PROJECT_PREFIX}_{name}")
    return value if value is not None else default


def get_project_bool(name: str, default: bool = False) -> bool:
    value = os.getenv(f"{PROJECT_PREFIX}_{name}")
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "y", "on"}


def get_project_int(name: str, default: int = 0) -> int:
    value = os.getenv(f"{PROJECT_PREFIX}_{name}")
    if value is None or value.strip() == "":
        return default
    try:
        return int(value)
    except ValueError:
        return default


def get_project_float(name: str, default: float = 0.0) -> float:
    value = os.getenv(f"{PROJECT_PREFIX}_{name}")
    if value is None or value.strip() == "":
        return default
    try:
        return float(value)
    except ValueError:
        return default


def get_project_list(name: str, default: Optional[list] = None) -> list:
    value = os.getenv(f"{PROJECT_PREFIX}_{name}")
    if value is None:
        return list(default) if default is not None else []
    return [item.strip() for item in value.split(",") if item.strip()]
