"""
Task 12: Maximum Subarray

Given nums, return the largest sum of a contiguous subarray (0-indexed).

Example:
    maximum_subarray(nums=[-2,1,-3,4,-1,2,1,-5,4]) -> 6  # [4,-1,2,1]

Args:
    nums (list[int]): List of integers (0-indexed)

Returns:
    int: Maximum subarray sum
"""


def maximum_subarray(nums: list[int]) -> int:
    if not nums:
        raise ValueError("Input array cannot be empty")

    current_sum = nums[0]
    max_sum = nums[0]

    for i in range(1, len(nums)):

        # Either extend the existing subarray or start a new one
        current_sum = max(nums[i], current_sum + nums[i])

        # Update the maximum subarray sum
        max_sum = max(max_sum, current_sum)

    return max_sum


'''
Complexity	       Value	        Explanation
Time	           O(n)	            Traverse the array once
Auxiliary Space	   O(1)	            Only two variables are maintained
'''
