import logging
import logging.config
from pathlib import Path
from typing import Optional

import yaml


def setup_logging(logging_config_path: str = "config/logging.yaml") -> None:
    """
    Initialize logging using a YAML logging configuration file.

    :param logging_config_path: Path to the logging YAML config relative to project root.
    :return: None
    """
    project_root = Path(__file__).resolve().parents[2]
    config_path = project_root / logging_config_path

    if not config_path.exists():
        # Fallback basic configuration
        logging.basicConfig(
            level=logging.INFO,
            format="%(asctime)s [%(levelname)s] %(name)s - %(message)s",
        )
        logging.getLogger(__name__).warning(
            "Logging config not found at %s. Using basicConfig.", config_path
        )
        return

    with config_path.open("r", encoding="utf-8") as f:
        config_dict = yaml.safe_load(f)

    logging.config.dictConfig(config_dict)


def get_logger(name: Optional[str] = None) -> logging.Logger:
    """Helper to get a logger."""
    return logging.getLogger(name or __name__)
