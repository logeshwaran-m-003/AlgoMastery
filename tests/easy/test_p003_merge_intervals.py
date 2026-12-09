import pytest

from problems.easy.p003_merge_intervals import merge_intervals


def test_merge_intervals_examples():
    assert merge_intervals(
        [[1, 3], [2, 6], [8, 10], [15, 18]]
    ) == [[1, 6], [8, 10], [15, 18]]

    assert merge_intervals(
        [[1, 4], [4, 5]]
    ) == [[1, 5]]


def test_merge_intervals_extra_cases():
    # Empty list
    assert merge_intervals([]) == []

    # Single interval
    assert merge_intervals([[1, 5]]) == [[1, 5]]

    # No overlapping intervals
    assert merge_intervals(
        [[1, 2], [4, 5], [7, 8]]
    ) == [[1, 2], [4, 5], [7, 8]]

    # All intervals overlap
    assert merge_intervals(
        [[1, 5], [2, 6], [3, 7]]
    ) == [[1, 7]]

    # Intervals are already sorted
    assert merge_intervals(
        [[1, 3], [4, 6], [7, 9]]
    ) == [[1, 3], [4, 6], [7, 9]]

    # Intervals are in reverse order
    assert merge_intervals(
        [[8, 10], [2, 6], [1, 3]]
    ) == [[1, 6], [8, 10]]

    # Nested intervals
    assert merge_intervals(
        [[1, 10], [2, 3], [4, 5]]
    ) == [[1, 10]]

    # Duplicate intervals
    assert merge_intervals(
        [[1, 3], [1, 3], [2, 4]]
    ) == [[1, 4]]

    # Negative values
    assert merge_intervals(
        [[-5, -1], [-3, 2], [4, 6]]
    ) == [[-5, 2], [4, 6]]

    # Intervals touching at endpoints
    assert merge_intervals(
        [[1, 2], [2, 3], [3, 4]]
    ) == [[1, 4]]

    # Zero-length intervals
    assert merge_intervals(
        [[1, 1], [1, 2], [3, 3]]
    ) == [[1, 2], [3, 3]]