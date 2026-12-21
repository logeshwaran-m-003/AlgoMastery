
import pytest

from problems.easy.p012_maximum_subarray import maximum_subarray


def test_maximum_subarray_examples():
    assert maximum_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6


def test_maximum_subarray_extra_cases():

    # Single element
    assert maximum_subarray([1]) == 1
    assert maximum_subarray([-5]) == -5

    # All positive numbers
    assert maximum_subarray([1, 2, 3, 4, 5]) == 15

    # All negative numbers
    assert maximum_subarray([-1, -2, -3, -4]) == -1

    # All zeros
    assert maximum_subarray([0, 0, 0, 0]) == 0

    # Mixed positive and negative numbers
    assert maximum_subarray([-2, 1, -3, 4, -1, 2, 1]) == 6

    # Maximum subarray at the beginning
    assert maximum_subarray([5, 4, -10, 2, 3]) == 9

    # Maximum subarray at the end
    assert maximum_subarray([-5, -2, 1, 4, 5]) == 10

    # Maximum subarray in the middle
    assert maximum_subarray([-5, 4, -1, 2, 1, -10]) == 6

    # Large negative values
    assert maximum_subarray([-1000, -2000, -3000]) == -1000

    # Large positive values
    assert maximum_subarray([1000, 2000, 3000]) == 6000

    # Alternating positive and negative numbers
    assert maximum_subarray([5, -10, 6, -2, 3]) == 7

    # Repeated positive and negative values
    assert maximum_subarray([-2, -2, 5, -2, -2]) == 5

    # Maximum sum is obtained by the entire array
    assert maximum_subarray([2, -1, 3, 4]) == 8

    # Maximum subarray contains one element
    assert maximum_subarray([-3, -2, 10, -5, -6]) == 10


def test_maximum_subarray_invalid_inputs():
    with pytest.raises(ValueError):
        maximum_subarray([])
