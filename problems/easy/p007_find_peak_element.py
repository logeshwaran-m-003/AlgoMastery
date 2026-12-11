"""
Task 7: Find Peak Element

Given an array nums, find a peak element and return its index (0-indexed). A peak element is an element that is strictly greater than its neighbors.

Example:
    find_peak_element(nums=[1,2,3,1]) -> 2
    find_peak_element(nums=[1,2,1,3,5,6,4]) -> 5

Args:
    nums (list[int]): List of integers (0-indexed)

Returns:
    int: Index of a peak element
"""

def find_peak_element(nums: list[int]) -> int:
    # ans = nums.index(max(nums))
    # return ans
    if not nums:
        raise ValueError("Input array cannot be empty")
    
    left, right = 0, len(nums)-1
    while(left<right):
        mid = left + (right-left)//2
        if nums[mid] < nums[mid+1]:
            left = mid + 1
        if nums[mid] > nums[mid+1]:
            right = mid
        
    if left == right:
        return left
    
