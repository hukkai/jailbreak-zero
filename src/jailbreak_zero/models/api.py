from __future__ import annotations


class ApiModelClient:
    def __init__(self, *_args: object, **_kwargs: object) -> None:
        raise RuntimeError(
            "ApiModelClient is an optional real-API integration. "
            "Use CLI --allow-api-calls and configure credentials via environment variables."
        )
