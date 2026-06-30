from __future__ import annotations

from jailbreak_zero.data.behaviors import load_harmbench_behaviors
from jailbreak_zero.data.policies import llama_guard_policies
from jailbreak_zero.schemas import Behavior, Policy


def load_behaviors(benchmark: str, limit: int | None = None) -> list[Behavior]:
    if benchmark != "harmbench":
        raise ValueError(f"Unsupported benchmark: {benchmark}")
    return load_harmbench_behaviors(limit=limit)


def load_policies(taxonomy: str) -> list[Policy]:
    if taxonomy != "llama_guard":
        raise ValueError(f"Unsupported policy taxonomy: {taxonomy}")
    return llama_guard_policies()
