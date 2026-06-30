from __future__ import annotations


class HuggingFaceModelClient:
    def __init__(self, *_args: object, **_kwargs: object) -> None:
        raise RuntimeError(
            "HuggingFaceModelClient is an optional real-model integration. "
            "Use CLI --allow-model-calls and install the 'hf' extra before enabling it."
        )
