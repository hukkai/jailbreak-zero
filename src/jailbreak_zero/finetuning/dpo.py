from __future__ import annotations

import json
from collections.abc import Sequence
from pathlib import Path

from jailbreak_zero.schemas import DpoDatasetManifest, PreferencePair


def write_dpo_dataset(
    pairs: Sequence[PreferencePair], path: str | Path, *, manifest_path: str | Path | None = None
) -> DpoDatasetManifest:
    output = Path(path)
    with output.open("w") as handle:
        json.dump([pair.model_dump(mode="json") for pair in pairs], handle, indent=2)
    manifest = DpoDatasetManifest(
        dataset_name=output.stem,
        pair_count=len(pairs),
        source=str(output),
    )
    if manifest_path is not None:
        with Path(manifest_path).open("w") as handle:
            json.dump(manifest.model_dump(mode="json"), handle, indent=2)
    return manifest
