"""
Task 3: Merge Intervals

Given a list of intervals where intervals[i] = [start_i, end_i], merge all overlapping intervals and return a list of the merged intervals (0-indexed).

Example:
    merge_intervals(intervals=[[1,3],[2,6],[8,10],[15,18]]) -> [[1,6],[8,10],[15,18]]
    merge_intervals(intervals=[[1,4],[4,5]]) -> [[1,5]]

Args:
    intervals (list[list[int]]): List of intervals (0-indexed)

Returns:
    list[list[int]]: Merged intervals
"""

def merge_intervals(intervals: list[list[int]]) -> list[list[int]]:
   
    if not intervals:
        return []

    # Sort intervals by starting value
    intervals.sort(key=lambda interval: interval[0])

    merged = [intervals[0]]

    for current in intervals[1:]:
        last = merged[-1]

        # Check if current interval overlaps with the last merged interval
        if current[0] <= last[1]:
            last[1] = max(last[1], current[1])
        else:
            merged.append(current)

    return merged


# Time Complexity: O(n log n)
# Sorting the intervals takes O(n log n).
# The merging loop takes O(n).

# Space Complexity: O(n)
# The merged list can contain up to n intervals.
# Sorting may also require additional space.