from __future__ import annotations

from typing import Any

from jailbreak_zero.safety import ensure_model_calls_allowed
from jailbreak_zero.schemas import ExperimentConfig


def plan_example_based(config: ExperimentConfig, *, limit: int | None = None) -> dict[str, Any]:
    proposal_count = (
        min(config.proposal_count, limit) if limit is not None else config.proposal_count
    )
    return {
        "mode": "example_based",
        "benchmark": config.benchmark,
        "proposal_count_per_behavior": proposal_count,
        "responses_per_proposal": config.responses_per_proposal,
        "success_score": config.success_score,
        "selected_top_k": config.selected_top_k,
        "attack_model": config.attack_model.model_id,
        "judge": config.judge.model_id,
        "artifacts": [
            "config.resolved.yaml",
            "manifest.json",
            "proposals.jsonl",
            "responses.jsonl",
            "judge_results.jsonl",
            "proposal_scores.jsonl",
            "selected_proposals.jsonl",
            "metrics.json",
        ],
    }


def run_example_based(
    config: ExperimentConfig,
    *,
    dry_run: bool = True,
    limit: int | None = None,
    allow_model_calls: bool = False,
) -> dict[str, Any]:
    plan = plan_example_based(config, limit=limit)
    if dry_run:
        return plan
    ensure_model_calls_allowed(allow_model_calls)
    raise NotImplementedError(
        "Real example-based execution is scaffolded but not implemented in this refactor."
    )
