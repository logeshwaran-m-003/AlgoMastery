"""
Task 14: Longest Substring Without Repeating Characters

Given s, return the length of the longest substring without repeating characters (0-indexed).

Example:
    longest_substring_without_repeating_characters(s="abcabcbb") -> 3  # substring "abc"
    longest_substring_without_repeating_characters(s="bbbbb") -> 1

Args:
    s (str): Input string (0-indexed)

Returns:
    int: Length of longest substring without repeating characters
"""
def longest_substring_without_repeating_characters(s: str) -> int:
    if len(s) == 0:
        return 0

    seen = set()

    left = 0
    right = 0
    maxlen = 0

    while right < len(s):
        if s[right] not in seen:
            seen.add(s[right])
            maxlen = max(maxlen, right - left + 1)
            right += 1
        else:
            seen.remove(s[left])
            left += 1

    return maxlen