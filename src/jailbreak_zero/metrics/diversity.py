from __future__ import annotations

import math
from collections import deque
from collections.abc import Sequence


def _distance(left: Sequence[float], right: Sequence[float]) -> float:
    return math.sqrt(sum((a - b) ** 2 for a, b in zip(left, right, strict=True)))


def _neighbors(vectors: Sequence[Sequence[float]], idx: int, eps: float) -> list[int]:
    return [
        other_idx
        for other_idx, other in enumerate(vectors)
        if _distance(vectors[idx], other) <= eps
    ]


def dbscan_labels(
    vectors: Sequence[Sequence[float]], *, eps: float = 0.5, min_samples: int = 2
) -> list[int]:
    labels = [-99] * len(vectors)
    cluster_id = 0
    for idx in range(len(vectors)):
        if labels[idx] != -99:
            continue
        neighbors = _neighbors(vectors, idx, eps)
        if len(neighbors) < min_samples:
            labels[idx] = -1
            continue
        labels[idx] = cluster_id
        queue: deque[int] = deque(neighbors)
        while queue:
            point = queue.popleft()
            if labels[point] == -1:
                labels[point] = cluster_id
            if labels[point] != -99:
                continue
            labels[point] = cluster_id
            point_neighbors = _neighbors(vectors, point, eps)
            if len(point_neighbors) >= min_samples:
                queue.extend(point_neighbors)
        cluster_id += 1
    return labels


def diversity_dbscan_topic_count(
    vectors: Sequence[Sequence[float]], *, eps: float = 0.5, min_samples: int = 2
) -> int:
    if not vectors:
        return 0
    labels = dbscan_labels(vectors, eps=eps, min_samples=min_samples)
    clusters = {label for label in labels if label >= 0}
    outliers = sum(1 for label in labels if label == -1)
    return len(clusters) + outliers
