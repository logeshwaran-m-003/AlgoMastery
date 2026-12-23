import pytest

from problems.easy.p015_group_anagrams import group_anagrams


def test_group_anagrams_examples():
    result = group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])

    expected = [["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]

    assert {frozenset(group) for group in result} == {
        frozenset(group) for group in expected
    }


def test_group_anagrams_extra_cases():
    # Empty input
    assert group_anagrams([]) == []

    # Single word
    assert group_anagrams(["hello"]) == [["hello"]]

    # All words are anagrams
    result = group_anagrams(["abc", "bca", "cab"])
    assert len(result) == 1
    assert set(result[0]) == {"abc", "bca", "cab"}

    # No anagrams
    result = group_anagrams(["dog", "cat", "sun"])
    assert len(result) == 3

    # Empty strings
    assert group_anagrams(["", ""]) == [["", ""]]

    # Duplicate words
    result = group_anagrams(["abc", "abc", "bca"])
    assert len(result) == 1
    assert result[0] == ["abc", "abc", "bca"]

    # Different character frequencies
    result = group_anagrams(["aab", "aba", "abb"])
    assert len(result) == 2