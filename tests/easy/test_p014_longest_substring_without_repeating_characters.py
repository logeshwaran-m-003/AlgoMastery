import pytest

from problems.easy.p014_longest_substring_without_repeating_characters import (
    longest_substring_without_repeating_characters
)


def test_examples():
    assert longest_substring_without_repeating_characters("abcabcbb") == 3
    assert longest_substring_without_repeating_characters("bbbbb") == 1


def test_extra_cases():
    # Empty string
    assert longest_substring_without_repeating_characters("") == 0

    # All unique characters
    assert longest_substring_without_repeating_characters("abcdef") == 6

    # Repeating characters
    assert longest_substring_without_repeating_characters("pwwkew") == 3

    # Two distinct characters
    assert longest_substring_without_repeating_characters("abba") == 2

    # Single character
    assert longest_substring_without_repeating_characters("a") == 1

    # Special characters
    assert longest_substring_without_repeating_characters("a!@a#") == 4

    # Spaces
    assert longest_substring_without_repeating_characters("a b c a") == 5

    # Case sensitivity
    assert longest_substring_without_repeating_characters("aAbB") == 4