"""
Task 5: Product of Array Except Self

Given an array nums, return an array output such that output[i] is equal to the product of all the elements of nums except nums[i].

Example:
    product_of_array_except_self(nums=[1,2,3,4]) -> [24,12,8,6]
    product_of_array_except_self(nums=[-1,1,0,-3,3]) -> [0,0,9,0,0]

Args:
    nums (list[int]): List of integers (0-indexed)

Returns:
    list[int]: Product of array except self
"""

def product_of_array_except_self(nums: list[int]) -> list[int]:

    # Array to store all left multiplication
    left = [0] * len(nums)

    # Array to store all right multiplication
    right = [0] * len(nums)

    left[0] = 1
    for i in range(1, len(nums)):
        left[i] = left[i - 1] * nums[i - 1]

    right[len(nums) - 1] = 1
    for i in range(len(nums) - 2, -1, -1):
        right[i] = right[i + 1] * nums[i + 1]

    ans = [0] * len(nums)
    for i in range(len(nums)):
        ans[i] = left[i] * right[i]

    return ans

'''The time complexity is O(n), because we traverse the array three times.
The auxiliary space complexity is O(n), because we use two additional arrays to store prefix and suffix products. 
The output array also requires O(n) space.'''