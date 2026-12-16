
import pytest

from problems.easy.p010_3sum import three_sum


def test_3sum_examples():
    assert three_sum([-1, 0, 1, 2, -1, -4]) == [
        [-1, -1, 2],
        [-1, 0, 1]
    ]

    assert three_sum([0, 1, 1]) == []

    assert three_sum([0, 0, 0]) == [[0, 0, 0]]


def test_3sum_extra_cases():

    # Empty list
    assert three_sum([]) == []

    # Less than 3 elements
    assert three_sum([1]) == []
    assert three_sum([1, -1]) == []

    # Exactly 3 elements
    assert three_sum([-1, 0, 1]) == [[-1, 0, 1]]

    # No valid triplets
    assert three_sum([1, 2, 3, 4]) == []

    # All positive numbers
    assert three_sum([1, 2, 3, 4, 5]) == []

    # All negative numbers
    assert three_sum([-1, -2, -3, -4]) == []

    # Multiple zeroes
    assert three_sum([0, 0, 0, 0, 0]) == [[0, 0, 0]]

    # Duplicate elements
    assert three_sum([-2, 0, 0, 2, 2]) == [[-2, 0, 2]]

    # Multiple valid triplets
    assert three_sum([-4, -2, -1, 0, 1, 2, 3, 4]) == [
        [-4, 0, 4],
        [-4, 1, 3],
        [-2, -1, 3],
        [-2, 0, 2],
        [-1, 0, 1]
    ]

    # Negative and positive numbers with duplicates
    assert three_sum([-1, -1, -1, 0, 1, 1, 1]) == [
        [-1, 0, 1]
    ]

    # Large values
    assert three_sum([-100000, 0, 100000]) == [
        [-100000, 0, 100000]
    ]
