"""Bounded ring buffer for rendered page byte sizes."""
from collections import deque


class PageSizeRotary:
    def __init__(self, capacity: int = 32) -> None:
        if capacity <= 0:
            raise ValueError(f"capacity must be positive, got {capacity}")
        self.capacity = capacity
        self._samples: deque[int] = deque(maxlen=capacity)

    def record(self, num_bytes: int) -> None:
        if isinstance(num_bytes, bool) or num_bytes < 0:
            raise ValueError("num_bytes must be a non-negative integer")
        self._samples.append(int(num_bytes))

    def avg_bytes(self) -> float:
        return sum(self._samples) / len(self._samples) if self._samples else 0.0

    def max_bytes(self) -> int:
        return max(self._samples) if self._samples else 0

    def clear(self) -> None:
        self._samples.clear()
