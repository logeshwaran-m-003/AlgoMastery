"""
Task 13: Next Permutation

Given nums, rearrange them into the lexicographically next greater permutation (0-indexed). If not possible, rearrange as the lowest possible order.

Example:
    next_permutation(nums=[1,2,3]) -> [1,3,2]
    next_permutation(nums=[3,2,1]) -> [1,2,3]

Args:
    nums (list[int]): List of integers (0-indexed)

Returns:
    list[int]: Next permutation
"""


def next_permutation(nums: list[int]) -> list[int]:
    n = len(nums)

    # Step 1: Find the pivot (first decreasing element from right)
    i = n - 2

    while i >= 0 and nums[i] >= nums[i + 1]:
        i -= 1

    # Step 2: Find the next greater element and swap
    if i >= 0:
        j = n - 1

        while nums[j] <= nums[i]:
            j -= 1

        nums[i], nums[j] = nums[j], nums[i]

    # Step 3: Reverse the suffix
    left = i + 1
    right = n - 1

    while left < right:
        nums[left], nums[right] = nums[right], nums[left]
        left += 1
        right -= 1

    return nums

'''

Complexity	           Value	Explanation
Time	                O(n)	Finding pivot, swapping and reversing
Auxiliary Space	        O(1)	In-place modifications; no additional data structures

'''

