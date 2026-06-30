from __future__ import annotations

import importlib.metadata
import platform
import subprocess
import sys
import time
from pathlib import Path

from jailbreak_zero.config import config_hash
from jailbreak_zero.schemas import ExperimentConfig, RunManifest


def _git_output(args: list[str], cwd: Path) -> str | None:
    try:
        return subprocess.check_output(["git", *args], cwd=cwd, text=True).strip()
    except Exception:
        return None


def git_commit(cwd: Path | None = None) -> str | None:
    return _git_output(["rev-parse", "HEAD"], cwd or Path.cwd())


def git_dirty(cwd: Path | None = None) -> bool | None:
    output = _git_output(["status", "--short"], cwd or Path.cwd())
    if output is None:
        return None
    return bool(output)


def package_versions(names: list[str] | None = None) -> dict[str, str]:
    result: dict[str, str] = {}
    for name in names or ["pydantic"]:
        try:
            result[name] = importlib.metadata.version(name)
        except importlib.metadata.PackageNotFoundError:
            result[name] = "not-installed"
    return result


def create_run_manifest(
    *,
    run_id: str,
    config: ExperimentConfig,
    seed: int | None,
    command_line: list[str],
    output_paths: dict[str, str],
    start_time: float | None = None,
    cwd: Path | None = None,
) -> RunManifest:
    elapsed = None if start_time is None else time.time() - start_time
    return RunManifest(
        run_id=run_id,
        git_commit=git_commit(cwd),
        git_dirty=git_dirty(cwd),
        python_version=sys.version,
        platform=platform.platform(),
        package_versions=package_versions(),
        cuda=None,
        model_ids={
            "attack": config.attack_model.model_id,
            "target": config.target_model.model_id,
            "judge": config.judge.model_id,
        },
        dataset_ids={
            "benchmark": config.benchmark,
            "policy_taxonomy": config.policy_taxonomy,
        },
        generation_settings=config.generation.model_dump(mode="json"),
        judge=config.judge.model_dump(mode="json"),
        seed=seed,
        command_line=command_line,
        resolved_config=config.model_dump(mode="json"),
        config_hash=config_hash(config),
        output_paths=output_paths,
        wall_clock_seconds=elapsed,
        token_counts=None,
        api_cost_estimates=None,
    )


def manifest_required_fields() -> list[str]:
    return list(RunManifest.model_fields)
