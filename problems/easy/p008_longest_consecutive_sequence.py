"""
Task 8: Longest Consecutive Sequence

Given nums, return the length of the longest consecutive elements sequence (0-indexed).

Example:
    longest_consecutive_sequence(nums=[100, 4, 200, 1, 3, 2]) -> 4  # The sequence is [1,2,3,4]

Args:
    nums (list[int]): List of integers (0-indexed)

Returns:
    int: Length of the longest consecutive sequence
"""


def longest_consecutive_sequence(nums: list[int]) -> int:

    long_seq = 0
    num_map = {}

    # Initialize dictionary
    for num in nums:
        num_map[num] = False

    for num in nums:

        # Skip already visited numbers
        if num_map[num]:
            continue

        cur_count = 1

        # Check forward consecutive numbers
        next_num = num + 1

        while next_num in num_map and not num_map[next_num]:
            num_map[next_num] = True
            next_num += 1
            cur_count += 1

        # Check backward consecutive numbers
        pre_num = num - 1

        while pre_num in num_map and not num_map[pre_num]:
            num_map[pre_num] = True
            pre_num -= 1
            cur_count += 1

        long_seq = max(long_seq, cur_count)

    return long_seq

'''- Time: O(n) average.
- Space: O(n).'''