"""Tests for PageSizeRotary."""
import pytest
from buildsite.page_size_rotary import PageSizeRotary


def test_page_size_rotary():
    r = PageSizeRotary(capacity=2)
    r.record(100)
    r.record(200)
    r.record(400)
    assert r.avg_bytes() == 300.0


def test_page_size_rotary_validation_max_and_clear():
    with pytest.raises(ValueError, match="positive"):
        PageSizeRotary(capacity=0)

    r = PageSizeRotary(capacity=3)
    with pytest.raises(ValueError, match="non-negative"):
        r.record(True)
    with pytest.raises(ValueError, match="non-negative"):
        r.record(-1)

    r.record(512)
    r.record(2048)
    assert r.max_bytes() == 2048
    r.clear()
    assert r.avg_bytes() == 0.0
    assert r.max_bytes() == 0
