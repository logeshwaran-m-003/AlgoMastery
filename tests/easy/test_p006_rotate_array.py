
import pytest

from problems.easy.p006_rotate_array import rotate_array


def test_rotate_array_examples():
    assert rotate_array([1, 2, 3, 4, 5, 6, 7], 3) == [5, 6, 7, 1, 2, 3, 4]
    assert rotate_array([-1, -100, 3, 99], 2) == [3, 99, -1, -100]


def test_rotate_array_extra_cases():
    # k = 0: No rotation
    assert rotate_array([1, 2, 3], 0) == [1, 2, 3]

    # k = 1: Rotate by one position
    assert rotate_array([1, 2, 3, 4], 1) == [4, 1, 2, 3]

    # k equals array length
    assert rotate_array([1, 2, 3], 3) == [1, 2, 3]

    # k greater than array length
    assert rotate_array([1, 2, 3], 5) == [2, 3, 1]

    # k is a multiple of array length
    assert rotate_array([1, 2, 3], 6) == [1, 2, 3]

    # Single-element array
    assert rotate_array([10], 3) == [10]

    # Empty array
    assert rotate_array([], 3) == []

    # Two-element array
    assert rotate_array([1, 2], 1) == [2, 1]

    # Duplicate elements
    assert rotate_array([1, 1, 2, 2], 2) == [2, 2, 1, 1]

    # Negative numbers
    assert rotate_array([-1, -2, -3, -4], 1) == [-4, -1, -2, -3]

    # Large rotation count
    assert rotate_array([1, 2, 3, 4, 5], 12) == [4, 5, 1, 2, 3]
