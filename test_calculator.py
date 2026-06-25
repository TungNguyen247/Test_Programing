import pytest
from calculator import cong, tru, nhan, chia


def test_cong():
    assert cong(3, 4) == 7
    assert cong(-1, 1) == 0
    assert cong(0, 0) == 0
    assert cong(1.5, 2.5) == 4.0


def test_tru():
    assert tru(10, 4) == 6
    assert tru(0, 5) == -5
    assert tru(-3, -3) == 0
    assert tru(5.5, 2.5) == 3.0


def test_nhan():
    assert nhan(3, 4) == 12
    assert nhan(-2, 5) == -10
    assert nhan(0, 100) == 0
    assert nhan(2.5, 4) == 10.0


def test_chia():
    assert chia(10, 2) == 5.0
    assert chia(7, 2) == 3.5
    assert chia(-6, 3) == -2.0
    assert chia(0, 5) == 0.0


def test_chia_cho_khong():
    with pytest.raises(ValueError, match="Không thể chia cho 0"):
        chia(5, 0)
