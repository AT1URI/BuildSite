import pytest
from src.buildsite.deploy_rotary import DeployRotary


def test_deploy_rotary():
    r = DeployRotary(capacity=3)
    for _ in range(4):
        r.record()
    assert len(r) == 3


def test_deploy_rotary_validation_utc_and_clear():
    with pytest.raises(ValueError, match="positive"):
        DeployRotary(capacity=0)

    r = DeployRotary(capacity=2)
    ts = r.record()
    assert "+00:00" in ts
    assert r.snapshots() == [ts]
    r.clear()
    assert len(r) == 0
