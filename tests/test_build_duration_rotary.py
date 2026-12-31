"""Tests for BuildDurationRotary."""
import pytest
from buildsite.build_duration_rotary import BuildDurationRotary


def test_build_duration_rotary():
    r = BuildDurationRotary(capacity=2)
    r.record(100.0)
    r.record(200.0)
    r.record(300.0)
    assert r.avg_ms() == 250.0


def test_build_duration_rotary_validation_max_and_clear():
    with pytest.raises(ValueError, match="positive"):
        BuildDurationRotary(capacity=0)

    r = BuildDurationRotary(capacity=3)
    with pytest.raises(ValueError, match="finite non-negative"):
        r.record(float("nan"))
    with pytest.raises(ValueError, match="finite non-negative"):
        r.record(float("inf"))

    r.record(12.5)
    r.record(42.0)
    assert r.max_ms() == 42.0
    r.clear()
    assert r.avg_ms() == 0.0
    assert r.max_ms() == 0.0
