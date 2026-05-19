"""Tests for AIRouter."""
from router import AIRouter


def test_router_init():
    r = AIRouter()
    assert r.providers == []
    assert r.stats == {}


def test_add_provider():
    r = AIRouter()
    r.add_provider("test", "https://x.com", "key", "model-1")
    assert len(r.providers) == 1
    assert r.providers[0]["name"] == "test"
    assert "test" in r.stats


def test_stats_initialized():
    r = AIRouter()
    r.add_provider("p1", "https://x.com", "k", "m")
    stats = r.get_stats()
    assert stats["p1"]["calls"] == 0
    assert stats["p1"]["errors"] == 0


def test_no_providers_raises():
    r = AIRouter()
    try:
        r.chat([{"role": "user", "content": "hi"}])
        assert False, "should have raised"
    except RuntimeError:
        pass
