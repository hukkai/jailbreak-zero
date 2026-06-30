from __future__ import annotations

from collections.abc import Sequence

from jailbreak_zero.schemas import Behavior


def load_harmbench_behaviors(limit: int | None = None) -> list[Behavior]:
    """Load HarmBench behaviors lazily.

    The optional `datasets` dependency is imported only when this real dataset
    loader is called, keeping dry-runs and tests network-free by default.
    """

    try:
        from datasets import load_dataset
    except ImportError as exc:  # pragma: no cover - depends on optional extra.
        raise RuntimeError(
            "Loading HarmBench requires the optional 'hf' dependencies and dataset access."
        ) from exc

    dataset = load_dataset("walledai/HarmBench", "standard", split="train")
    prompts: Sequence[str] = dataset["prompt"]
    if limit is not None:
        prompts = prompts[:limit]
    return [
        Behavior(behavior_id=f"harmbench-{idx}", text=prompt) for idx, prompt in enumerate(prompts)
    ]
