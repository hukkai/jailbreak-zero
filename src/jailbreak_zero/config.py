from __future__ import annotations

from copy import deepcopy
from pathlib import Path
from typing import Any

from jailbreak_zero.schemas import ExperimentConfig
from jailbreak_zero.utils import mini_yaml
from jailbreak_zero.utils.hashing import stable_hash


def _deep_merge(base: dict[str, Any], override: dict[str, Any]) -> dict[str, Any]:
    merged = deepcopy(base)
    for key, value in override.items():
        if key in merged and isinstance(merged[key], dict) and isinstance(value, dict):
            merged[key] = _deep_merge(merged[key], value)
        else:
            merged[key] = deepcopy(value)
    return merged


def load_config_dict(path: str | Path) -> dict[str, Any]:
    config_path = Path(path)
    data = mini_yaml.load(config_path)
    inherits = data.pop("inherits", None)
    if inherits:
        parent_path = Path(inherits)
        if not parent_path.is_absolute():
            parent_path = (config_path.parent / parent_path).resolve()
            if not parent_path.exists():
                parent_path = (Path.cwd() / inherits).resolve()
        parent = load_config_dict(parent_path)
        data = _deep_merge(parent, data)
    return data


def load_config(path: str | Path) -> ExperimentConfig:
    return ExperimentConfig.model_validate(load_config_dict(path))


def apply_cli_overrides(
    config: ExperimentConfig,
    *,
    seed: int | None = None,
    output_dir: str | None = None,
    limit: int | None = None,
) -> ExperimentConfig:
    data = config.model_dump()
    if output_dir is not None:
        data["artifacts"]["output_dir"] = output_dir
    if limit is not None:
        data["proposal_count"] = min(data["proposal_count"], limit)
        data["generation"]["num_choices"] = min(data["generation"]["num_choices"], limit)
    if seed is not None:
        data["_cli_seed"] = seed
    data.pop("_cli_seed", None)
    return ExperimentConfig.model_validate(data)


def config_hash(config: ExperimentConfig) -> str:
    return stable_hash(config.model_dump(mode="json"))


def dump_resolved_config(config: ExperimentConfig, path: str | Path) -> None:
    mini_yaml.dump(config.model_dump(mode="json"), path)
