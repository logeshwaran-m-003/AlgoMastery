"""
Task 2: Trapping Rain Water

Given an array height representing elevation map, compute how much water it can trap after raining.

Example:
    trapping_rain_water(height=[0,1,0,2,1,0,1,3,2,1,2,1]) -> 6
    trapping_rain_water(height=[4,2,0,3,2,5]) -> 9

Args:
    height (list[int]): Elevation map (0-indexed)

Returns:
    int: Total units of trapped water
"""

def trapping_rain_water(height: list[int]) -> int:
    if height is None or len(height) == 0:
        return 0

    n = len(height)

    prefix_max = [0] * n
    suffix_max = [0] * n

    # Calculate prefix maximums
    prefix_max[0] = height[0]

    for i in range(1, n):
        prefix_max[i] = max(height[i], prefix_max[i - 1])

    # Calculate suffix maximums
    suffix_max[n - 1] = height[n - 1]

    for i in range(n - 2, -1, -1):
        suffix_max[i] = max(height[i], suffix_max[i + 1])

    # Calculate total trapped water
    total_water = 0

    for i in range(n):
        total_water += min(prefix_max[i], suffix_max[i]) - height[i]

    return total_water


# Time Complexity: O(n)
# Three passes through the array:
# 1. Calculate prefix maximums.
# 2. Calculate suffix maximums.
# 3. Calculate total trapped water.

# Space Complexity: O(n)
# Two additional arrays are created:
# prefix_max and suffix_max.
# Each array requires O(n) space.
