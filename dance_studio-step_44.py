# === Stage 44: Журнал действий ===
# Project: DanceStudio
import logging
from datetime import datetime


def configure_logging(log_dir, log_file, level=logging.INFO):
    if log_dir and not os.path.exists(log_dir):
        os.makedirs(log_dir)
    log_path = os.path.join(log_dir, log_file)
    logger = logging.getLogger("dancestudio")
    logger.setLevel(level)
    if logger.handlers:
        return logger
    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )
    file_handler = logging.FileHandler(log_path)
    file_handler.setLevel(level)
    file_handler.setFormatter(formatter)
    stream_handler = logging.StreamHandler()
    stream_handler.setLevel(level)
    stream_handler.setFormatter(formatter)
    logger.addHandler(file_handler)
    logger.addHandler(stream_handler)
    logger.propagate = False
    return logger


def log_action(logger, action, entity_type, entity_id, details=None):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    if details:
        logger.info("%s | entity=%s | id=%s | details=%s", action, entity_type, entity_id, details)
    else:
        logger.info("%s | entity=%s | id=%s", action, entity_type, entity_id)


def set_log_level(logger, level_name):
    level = getattr(logging, level_name.upper(), logging.INFO)
    logger.setLevel(level)
    for handler in logger.handlers:
        handler.setLevel(level)
    return level


def get_log_level(logger):
    return logger.level


def enable_debug_logging(logger):
    set_log_level(logger, "DEBUG")


def disable_debug_logging(logger):
    set_log_level(logger, "ERROR")
