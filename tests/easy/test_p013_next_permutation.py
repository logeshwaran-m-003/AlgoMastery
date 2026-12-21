
import pytest

from problems.easy.p013_next_permutation import next_permutation


def test_next_permutation_examples():
    assert next_permutation([1, 2, 3]) == [1, 3, 2]
    assert next_permutation([3, 2, 1]) == [1, 2, 3]


def test_next_permutation_extra_cases():

    # Single element
    assert next_permutation([1]) == [1]

    # Two elements - ascending
    assert next_permutation([1, 2]) == [2, 1]

    # Two elements - descending
    assert next_permutation([2, 1]) == [1, 2]

    # Already in descending order
    assert next_permutation([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]

    # Already in ascending order
    assert next_permutation([1, 2, 3, 4]) == [1, 2, 4, 3]

    # Duplicate elements
    assert next_permutation([1, 1, 5]) == [1, 5, 1]

    # All elements are duplicates
    assert next_permutation([2, 2, 2]) == [2, 2, 2]

    # Multiple duplicate elements
    assert next_permutation([1, 2, 2, 3]) == [1, 2, 3, 2]

    # Pivot at the beginning
    assert next_permutation([1, 5, 4, 3, 2]) == [2, 1, 3, 4, 5]

    # Pivot near the end
    assert next_permutation([1, 2, 3, 5, 4]) == [1, 2, 4, 3, 5]

    # Negative numbers
    assert next_permutation([-1, -3, -2]) == [-1, -2, -3]

    # Mixed positive, negative and zero
    assert next_permutation([-1, 0, 2, 1]) == [-1, 1, 0, 2]

    # Larger input
    assert next_permutation([1, 3, 5, 4, 2]) == [1, 4, 2, 3, 5]

    # All elements in descending order with duplicates
    assert next_permutation([3, 2, 2, 1]) == [1, 2, 2, 3]


def test_next_permutation_empty_input():
    assert next_permutation([]) == []
