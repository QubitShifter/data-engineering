import os
import re
from pathlib import Path
from typing import Any, Dict

import yaml
from dotenv import load_dotenv


_ENV_VAR_PATTERN = re.compile(r"\$\{([^}]+)\}")


def _expand_env_vars(value: Any) -> Any:
    """Recursively expand ${VAR} placeholders in strings using environment variables."""
    if isinstance(value, str):
        def replace(match: re.Match) -> str:
            var_name = match.group(1)
            return os.getenv(var_name, "")

        return _ENV_VAR_PATTERN.sub(replace, value)

    if isinstance(value, dict):
        return {k: _expand_env_vars(v) for k, v in value.items()}

    if isinstance(value, list):
        return [_expand_env_vars(v) for v in value]

    return value


def load_config(env: str = None) -> Dict[str, Any]:
    """
    Load ETL configuration based on environment (dev/prod).
    Reads from .env and config/config.<env>.yaml
    """
    base_dir = Path(__file__).resolve().parents[2]  # go up to project root (etl/)
    config_dir = base_dir / "config"

    # Load .env
    env_file = config_dir / ".env"
    if env_file.exists():
        load_dotenv(env_file)
    else:
        print(f"WARNING: .env file not found at: {env_file}")

    if env is None:
        env = os.getenv("environment", "dev")

    config_path = config_dir / f"config.{env}.yaml"
    if not config_path.exists():
        raise FileNotFoundError(f"Config file not found: {config_path}")

    with config_path.open("r", encoding="utf-8") as f:
        config_raw = yaml.safe_load(f) or {}

    config_expanded = _expand_env_vars(config_raw)
    return config_expanded
