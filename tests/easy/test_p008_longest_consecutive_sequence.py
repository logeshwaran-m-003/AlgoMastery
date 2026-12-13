
import pytest

from problems.easy.p008_longest_consecutive_sequence import longest_consecutive_sequence


def test_longest_consecutive_sequence_examples():
    assert longest_consecutive_sequence([100, 4, 200, 1, 3, 2]) == 4
    assert longest_consecutive_sequence([0, 3, 7, 2, 5, 8, 4, 6, 0, 1]) == 9


def test_longest_consecutive_sequence_extra_cases():
    # Empty list
    assert longest_consecutive_sequence([]) == 0

    # Single element
    assert longest_consecutive_sequence([5]) == 1

    # Two consecutive elements
    assert longest_consecutive_sequence([1, 2]) == 2

    # Two non-consecutive elements
    assert longest_consecutive_sequence([1, 5]) == 1

    # All elements are consecutive
    assert longest_consecutive_sequence([1, 2, 3, 4, 5]) == 5

    # No consecutive elements
    assert longest_consecutive_sequence([10, 20, 30, 40]) == 1

    # Duplicate elements
    assert longest_consecutive_sequence([1, 2, 2, 3, 3, 4]) == 4

    # All elements are duplicates
    assert longest_consecutive_sequence([7, 7, 7, 7]) == 1

    # Negative numbers
    assert longest_consecutive_sequence([-4, -3, -2, -1]) == 4

    # Mixed positive and negative numbers
    assert longest_consecutive_sequence([-2, -1, 0, 1, 5, 6]) == 4

    # Large gaps between sequences
    assert longest_consecutive_sequence([1, 2, 100, 101, 102, 103]) == 4

    # Unsorted input
    assert longest_consecutive_sequence([5, 2, 4, 1, 3]) == 5

    # Integer boundaries
    assert longest_consecutive_sequence([-1, 0, 1]) == 3
