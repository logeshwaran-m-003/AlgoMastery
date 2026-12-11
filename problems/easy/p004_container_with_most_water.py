"""
Task 4: Container With Most Water

Given an array height, find two lines that together with the x-axis form a container, such that the container contains the most water.

Example:
    container_with_most_water(height=[1,8,6,2,5,4,8,3,7]) -> 49
    container_with_most_water(height=[1,1]) -> 1

Args:
    height (list[int]): Heights of lines (0-indexed)

Returns:
    int: Maximum area of water container
"""

def container_with_most_water(height: list[int]) -> int:
    left = 0
    right = len(height) - 1

    max_area = 0

    while left < right:
        width = right - left
        current_height = min(height[left], height[right])

        area = width * current_height
        max_area = max(max_area, area)

        # Move the pointer with the smaller height
        if height[left] < height[right]:
            left += 1
        else:
            right -= 1

    return max_area

# Time Complexity: O(n)
# Each pointer moves toward the other pointer.
# Every element is processed at most once.

# Space Complexity: O(1)
# Only a fixed number of variables are used.
# No additional arrays or data structures are created.
