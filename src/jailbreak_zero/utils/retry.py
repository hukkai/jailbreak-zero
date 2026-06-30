from __future__ import annotations

import time
from collections.abc import Callable
from typing import TypeVar

T = TypeVar("T")


def with_retries(fn: Callable[[], T], attempts: int = 3, delay_seconds: float = 0.5) -> T:
    last_error: Exception | None = None
    for attempt in range(attempts):
        try:
            return fn()
        except Exception as exc:  # pragma: no cover - exercised by integrations.
            last_error = exc
            if attempt + 1 < attempts:
                time.sleep(delay_seconds * (2**attempt))
    assert last_error is not None
    raise last_error
