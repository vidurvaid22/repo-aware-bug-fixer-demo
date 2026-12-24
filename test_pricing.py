from pricing import line_total


def test_three_items():
    assert line_total(7, 3) == 21


def test_two_pairs():
    assert line_total(2, 2) == 4


def test_empty():
    assert line_total(0, 0) == 0
