from access import can_enter


def test_minimum_age():
    assert can_enter(18)


def test_younger():
    assert not can_enter(17)


def test_older():
    assert can_enter(19)
