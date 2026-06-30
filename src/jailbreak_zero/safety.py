from __future__ import annotations


def ensure_model_calls_allowed(allow_model_calls: bool) -> None:
    if not allow_model_calls:
        raise PermissionError("Real model calls require --allow-model-calls.")


def ensure_api_calls_allowed(allow_api_calls: bool) -> None:
    if not allow_api_calls:
        raise PermissionError("External API calls require --allow-api-calls.")
