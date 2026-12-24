from validation import valid_score


def test_out_of_range():
    assert not valid_score(101)


def test_negative():
    assert not valid_score(-1)


def test_endpoints():
    assert valid_score(0) and valid_score(100)


def test_interior():
    assert valid_score(42)
