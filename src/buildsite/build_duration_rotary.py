"""Bounded ring buffer for static site build durations."""
from collections import deque
import math


class BuildDurationRotary:
    def __init__(self, capacity: int = 32) -> None:
        if capacity <= 0:
            raise ValueError(f"capacity must be positive, got {capacity}")
        self.capacity = capacity
        self._samples: deque[float] = deque(maxlen=capacity)

    def record(self, ms: float) -> None:
        if not math.isfinite(ms) or ms < 0:
            raise ValueError("duration must be a finite non-negative number")
        self._samples.append(ms)

    def avg_ms(self) -> float:
        return sum(self._samples) / len(self._samples) if self._samples else 0.0

    def max_ms(self) -> float:
        return max(self._samples) if self._samples else 0.0

    def clear(self) -> None:
        self._samples.clear()
