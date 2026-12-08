from problems.easy.p001_two_sum import two_sum


def test_two_sum_examples():
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]


def test_two_sum_extra_cases():
    assert two_sum([1, 2, 3], 4) == [0, 2]


def test_two_sum_duplicates():
    assert two_sum([3, 3], 6) == [0, 1]


def test_two_sum_negative_numbers():
    assert two_sum([-1, -2, -3, -4], -6) == [1, 3]


def test_two_sum_zeroes():
    assert two_sum([0, 4, 3, 0], 0) == [0, 3]