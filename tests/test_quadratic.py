import pytest

from quadratic import solve


def test_environment():
    assert True


def test_two_distinct_real_roots():
    roots = solve(1, -3, 2)

    assert roots == pytest.approx((1.0, 2.0))