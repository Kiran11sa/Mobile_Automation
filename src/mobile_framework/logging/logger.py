
import logging
from datetime import datetime
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[3]
LOG_DIR = PROJECT_ROOT / "logs"
LOG_DIR.mkdir(parents=True, exist_ok=True)

_loggers = {}


def configure_logger(platform="android"):
    platform = platform.lower()
    logger_name = f"{platform}_mobile_automation"

    logger = logging.getLogger(logger_name)

    if logger.handlers:
        _loggers[platform] = logger
        return logger

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    log_file = LOG_DIR / f"{platform}_mobile_{timestamp}.log"

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )

    logger.setLevel(logging.INFO)
    logger.propagate = False

    console_handler = logging.StreamHandler()
    file_handler = logging.FileHandler(
        log_file, encoding="utf-8"
    )

    for handler in (console_handler, file_handler):
        handler.setFormatter(formatter)
        logger.addHandler(handler)

    _loggers[platform] = logger

    logger.info(
        "========== %s AUTOMATION EXECUTION STARTED ==========",
        platform.upper()
    )
    logger.info("Log file: %s", log_file)

    return logger


def get_logger(name, platform="android"):
    if platform not in _loggers:
        configure_logger(platform)

    return _loggers[platform].getChild(name)
