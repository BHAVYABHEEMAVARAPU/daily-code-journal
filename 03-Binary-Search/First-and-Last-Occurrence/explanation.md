# First and Last Occurrence

**Problem:** First and Last Occurrence of a Number  
**Topic:** Binary Search / Arrays  
**Approach:** Two Pointers (Linear Traversal)  
**Status:** Initial Approach Completed

## Problem Description

Given a sorted array and a target value, find the first and last positions of the target. If the target is not present, return `[-1, -1]`.

## My Approach – Two Pointers

1. Initialize `l` at the beginning and `r` at the end of the array.
2. Check whether both elements at the pointers equal the target.
3. If the left element is smaller than the target, move the left pointer forward.
4. Otherwise, move the right pointer backward.
5. Return the two indices when both pointers reach the target.
6. If the pointers cross, return `[-1, -1]`.

## Python Implementation

```python
class Solution:
    def searchRange(self, nums, target):
        n = len(nums)
        l, r = 0, n - 1

        while l <= r:
            if nums[l] == target and nums[r] == target:
                return [l, r]

            if nums[l] < target:
                l += 1
            else:
                r -= 1

        return [-1, -1]
```

## Example

Input:
```python
nums = [5, 7, 7, 8, 8, 10]
target = 8
```

Output:
```python
[3, 4]
```

## Complexity Analysis

- **Time Complexity:** O(n) – In the worst case, the pointers traverse the array.
- **Auxiliary Space Complexity:** O(1) – Only two pointers are used.

## Key Learnings

- Using two pointers to search from both ends.
- Finding the first and last occurrence in a sorted array.
- Understanding how sorted order helps eliminate unnecessary comparisons.
- Recognizing that binary search can improve the solution to O(log n).

## Future Optimization

Implement two binary searches: one for the first occurrence and another for the last occurrence.
