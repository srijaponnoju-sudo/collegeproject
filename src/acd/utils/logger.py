"""Central logging. Never log packet payloads, credentials or raw traffic."""
import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path


def setup_logging(log_dir: Path, level: str = "INFO", file: str = "acd.log",
                  max_bytes: int = 5_000_000, backup_count: int = 3) -> logging.Logger:
    log_dir.mkdir(parents=True, exist_ok=True)
    logger = logging.getLogger("acd")
    for handler in list(logger.handlers):
        handler.close()
        logger.removeHandler(handler)
    logger.setLevel(level)
    formatter = logging.Formatter("%(asctime)s %(levelname)s %(name)s: %(message)s")
    for handler in (logging.StreamHandler(),
                    RotatingFileHandler(log_dir / file, maxBytes=max_bytes,
                                        backupCount=backup_count, encoding="utf-8")):
        handler.setFormatter(formatter)
        logger.addHandler(handler)
    return logger
