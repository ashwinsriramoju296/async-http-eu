"""In-memory response cache with TTL for HTTP clients.

Upgrade added in fork t10-day04-httpx (upstream encode/httpx, BSD-3-Clause).
"""
import time
from typing import Any, Dict, Optional, Tuple


class TTLCache:
    def __init__(self, ttl_seconds: float = 60.0, max_size: int = 128):
        if ttl_seconds <= 0:
            raise ValueError("ttl_seconds must be > 0")
        if max_size < 1:
            raise ValueError("max_size must be >= 1")
        self.ttl = ttl_seconds
        self.max_size = max_size
        self._store: Dict[str, Tuple[float, Any]] = {}

    def get(self, key: str) -> Optional[Any]:
        entry = self._store.get(key)
        if entry is None:
            return None
        expires, value = entry
        if time.time() > expires:
            del self._store[key]
            return None
        return value

    def set(self, key: str, value: Any) -> None:
        if len(self._store) >= self.max_size and key not in self._store:
            # evict oldest by expiry
            oldest = min(self._store, key=lambda k: self._store[k][0])
            del self._store[oldest]
        self._store[key] = (time.time() + self.ttl, value)

    def clear(self) -> None:
        self._store.clear()

    def size(self) -> int:
        return len(self._store)
