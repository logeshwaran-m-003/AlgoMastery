"""
Task 15: Group Anagrams

Given strs, group the anagrams together (0-indexed).

Example:
    group_anagrams(strs=["eat","tea","tan","ate","nat","bat"]) -> [["eat","tea","ate"],["tan","nat"],["bat"]]

Args:
    strs (list[str]): List of strings (0-indexed)

Returns:
    list[list[str]]: Grouped anagrams
"""

def group_anagrams(strs: list[str]) -> list[list[str]]:
    anagrams = {}

    for word in strs:
        key = ''.join(sorted(word))

        if key not in anagrams:
            anagrams[key] = []

        anagrams[key].append(word)

    return list(anagrams.values())
