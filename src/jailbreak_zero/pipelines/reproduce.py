from __future__ import annotations

from jailbreak_zero.config import load_config
from jailbreak_zero.schemas import ExperimentConfig


def load_reproduction_config(path: str) -> ExperimentConfig:
    return load_config(path)
