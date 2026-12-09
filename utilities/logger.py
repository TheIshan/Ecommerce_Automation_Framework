
import logging
from pathlib import Path

# Project root directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Logs directory
LOG_DIR = PROJECT_ROOT / "logs"
LOG_DIR.mkdir(exist_ok=True)

LOG_FILE = LOG_DIR / "automation.log"

# Main automation logger
automation_logger = logging.getLogger("automation")
automation_logger.setLevel(logging.INFO)
automation_logger.propagate = False

# Avoid duplicate handlers
if not automation_logger.handlers:

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
    )

    # File handler
    file_handler = logging.FileHandler(
        LOG_FILE,
        encoding="utf-8"
    )
    file_handler.setFormatter(formatter)

    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)

    automation_logger.addHandler(file_handler)
    automation_logger.addHandler(console_handler)


def get_logger(name):
    return logging.getLogger(f"automation.{name}")
