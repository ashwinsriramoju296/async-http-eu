import time

import pytest

from upgrade import TTLCache


def test_set_and_get():
    c = TTLCache(ttl_seconds=10)
    c.set("a", 42)
    assert c.get("a") == 42


def test_miss_returns_none():
    c = TTLCache()
    assert c.get("nope") is None


def test_expiry():
    c = TTLCache(ttl_seconds=0.05)
    c.set("a", 1)
    time.sleep(0.1)
    assert c.get("a") is None


def test_eviction_at_capacity():
    c = TTLCache(ttl_seconds=10, max_size=2)
    c.set("a", 1)
    c.set("b", 2)
    c.set("c", 3)
    assert c.size() == 2
    assert c.get("c") == 3


def test_validation():
    with pytest.raises(ValueError):
        TTLCache(ttl_seconds=0)
    with pytest.raises(ValueError):
        TTLCache(max_size=0)
