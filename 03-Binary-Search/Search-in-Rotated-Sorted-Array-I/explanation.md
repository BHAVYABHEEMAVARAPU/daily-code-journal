# Search in Rotated Sorted Array I

**Problem:** Search in Rotated Sorted Array I  
**Topic:** Binary Search / Arrays  
**Approach:** Linear Search  
**Status:** Initial Approach Completed

## Problem Description

Given a rotated sorted array and a target value, find the index of the target. If the target is not present, return `-1`.

## My Approach – Linear Search

1. Traverse the array using a `for` loop.
2. Compare each element with the target `k`.
3. If the target is found, return its index.
4. If the loop finishes without finding the target, return `-1`.

## Python Implementation

```python
class Solution:
    def search(self, nums, k):
        for i in range(len(nums)):
            if nums[i] == k:
                return i
        return -1
```

## Example

Input:
```python
nums = [4, 5, 6, 7, 0, 1, 2]
k = 0
```

Output:
```python
4
```

## Complexity Analysis

- **Time Complexity:** O(n) – The algorithm may traverse the entire array.
- **Auxiliary Space Complexity:** O(1) – No additional data structures are used.

## Key Learnings

- Implementing linear search.
- Finding an element in a rotated sorted array.
- Returning the index of the target.
- Returning `-1` when the target is absent.
- Understanding that the sorted structure can be used to optimize searching.

## Future Optimization

Implement binary search by identifying which half of the rotated array is sorted.
