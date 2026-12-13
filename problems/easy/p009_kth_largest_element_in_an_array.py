"""
Task 9: Kth Largest Element in an Array

Given an array nums and an integer k, return the kth largest element in the array (1-indexed).

Example:
    kth_largest_element_in_an_array(nums=[3,2,1,5,6,4], k=2) -> 5
    kth_largest_element_in_an_array(nums=[3,2,3,1,2,4,5,5,6], k=4) -> 4

Args:
    nums (list[int]): List of integers (0-indexed)
    k (int): The kth position (1-indexed)

Returns:
    int: The kth largest element
"""
import heapq

def kth_largest_element_in_an_array(nums: list[int], k: int) -> int:
    # num_arr = sorted(nums, reverse=True)
    # return num_arr[k-1]
    
    min_heap = []

    for num in nums:
        heapq.heappush(min_heap, num)

        if len(min_heap) > k:
            heapq.heappop(min_heap)

    return min_heap[0]  


'''

Operation	                Complexity
heappush()	                O(log k)
heappop()	                O(log k)
Process all elements	    O(n log k)
Heap space	                O(k)

Overall:
- Time: O(n log k)
- Space: O(k)

'''

