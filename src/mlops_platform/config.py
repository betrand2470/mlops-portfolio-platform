from pathlib import Path
from typing import Any
import yaml


def _deep_merge(base: dict[str, Any], override: dict[str, Any]) -> dict[str, Any]:
    result = base.copy()
    for key, value in override.items():
        if key in result and isinstance(result[key], dict) and isinstance(value, dict):
            result[key] = _deep_merge(result[key], value)
        else:
            result[key] = value
    return result


def load_config(config_path: str | Path) -> dict[str, Any]:
    config_path = Path(config_path)

    with config_path.open("r") as file:
        config = yaml.safe_load(file)

    if "extends" in config:
        base_path = Path(config["extends"])
        with base_path.open("r") as base_file:
            base_config = yaml.safe_load(base_file)

        config = _deep_merge(base_config, config)
        config.pop("extends")

    return config