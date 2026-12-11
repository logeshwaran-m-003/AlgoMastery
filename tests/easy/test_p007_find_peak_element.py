
import pytest

from problems.easy.p007_find_peak_element import find_peak_element


def test_find_peak_element_examples():
    assert find_peak_element([1, 2, 3, 1]) == 2


def test_find_peak_element_extra_cases():

    # Peak at the beginning
    assert find_peak_element([5, 3, 2, 1]) == 0

    # Peak at the end
    assert find_peak_element([1, 2, 3, 5]) == 3

    # Peak in the middle
    assert find_peak_element([1, 3, 5, 2, 1]) == 2

    # Single element
    assert find_peak_element([10]) == 0

    # Two elements - first is peak
    assert find_peak_element([5, 3]) == 0

    # Two elements - second is peak
    assert find_peak_element([2, 5]) == 1

    # Strictly increasing array
    assert find_peak_element([1, 2, 3, 4, 5]) == 4

    # Strictly decreasing array
    assert find_peak_element([5, 4, 3, 2, 1]) == 0

    # Multiple peak elements - any valid peak index
    nums = [1, 3, 2, 4, 1]
    index = find_peak_element(nums)
    assert nums[index] > nums[index - 1] if index > 0 else True
    assert nums[index] > nums[index + 1] if index < len(nums) - 1 else True

    # Negative numbers
    assert find_peak_element([-5, -2, -8]) == 1

    # Large values
    assert find_peak_element([100, 500, 200]) == 1

    # Peak at the beginning with negative values
    assert find_peak_element([0, -1, -2]) == 0

    # Peak at the end with negative values
    assert find_peak_element([-3, -2, 0]) == 2


def test_find_peak_element_empty_array():
    with pytest.raises(ValueError):
        find_peak_element([])
