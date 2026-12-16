
import pytest

from problems.easy.p011_spiral_matrix import spiral_matrix


def test_spiral_matrix_examples():
    assert spiral_matrix([
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ]) == [1, 2, 3, 6, 9, 8, 7, 4, 5]

    assert spiral_matrix([
        [1, 2, 3, 4],
        [5, 6, 7, 8],
        [9, 10, 11, 12]
    ]) == [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]


def test_spiral_matrix_extra_cases():

    # Empty matrix
    assert spiral_matrix([]) == []

    # Matrix with empty row
    assert spiral_matrix([[]]) == []

    # Single element
    assert spiral_matrix([[1]]) == [1]

    # Single row
    assert spiral_matrix([[1, 2, 3, 4]]) == [1, 2, 3, 4]

    # Single column
    assert spiral_matrix([[1], [2], [3], [4]]) == [1, 2, 3, 4]

    # Two rows
    assert spiral_matrix([
        [1, 2, 3],
        [4, 5, 6]
    ]) == [1, 2, 3, 6, 5, 4]

    # Two columns
    assert spiral_matrix([
        [1, 2],
        [3, 4],
        [5, 6]
    ]) == [1, 2, 4, 6, 5, 3]

    # 3x3 matrix
    assert spiral_matrix([
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ]) == [1, 2, 3, 6, 9, 8, 7, 4, 5]

    # 4x4 matrix
    assert spiral_matrix([
        [1, 2, 3, 4],
        [5, 6, 7, 8],
        [9, 10, 11, 12],
        [13, 14, 15, 16]
    ]) == [
        1, 2, 3, 4, 8, 12, 16, 15,
        14, 13, 9, 5, 6, 7, 11, 10
    ]

    # Negative numbers
    assert spiral_matrix([
        [-1, -2],
        [-3, -4]
    ]) == [-1, -2, -4, -3]

    # Matrix containing zeros
    assert spiral_matrix([
        [0, 0],
        [0, 0]
    ]) == [0, 0, 0, 0]
