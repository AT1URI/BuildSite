"""Buildsite deploy rotary – bounded ring of deploy timestamps."""
from collections import deque
from datetime import datetime, timezone
from typing import List


class DeployRotary:
    def __init__(self, capacity: int = 5):
        if capacity <= 0:
            raise ValueError(f"capacity must be positive, got {capacity}")
        self.capacity = capacity
        self._buf: deque = deque(maxlen=capacity)

    def record(self) -> str:
        ts = datetime.now(timezone.utc).isoformat()
        self._buf.append(ts)
        return ts

    def snapshots(self) -> List[str]:
        return list(self._buf)

    def clear(self) -> None:
        self._buf.clear()

    def __len__(self) -> int:
        return len(self._buf)
