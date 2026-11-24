# Binary Search

**Problem:** Binary Search  
**Topic:** Binary Search  
**Approach:** Iterative Binary Search  
**Status:** Completed

## Problem Description

Given a sorted array of integers and a target value, return the index of the target if it exists. Otherwise, return `-1`.

## My Approach – Iterative Binary Search

1. Initialize two pointers: `l` at index 0 and `h` at the last index.
2. Calculate the middle index using `(l + h) // 2`.
3. Compare the middle element with the target.
4. If they are equal, return the middle index.
5. If the middle element is greater than the target, search the left half.
6. Otherwise, search the right half.
7. Continue until the target is found or the search space becomes empty.

## Python Implementation

```python
class Solution:
    def search(self, nums: List[int], target: int) -> int:
        n = len(nums)
        l, h = 0, n - 1

        while l <= h:
            mid = (l + h) // 2

            if nums[mid] == target:
                return mid
            elif nums[mid] > target:
                h = mid - 1
            else:
                l = mid + 1

        return -1
```

## Example

Input:
```python
nums = [-1, 0, 3, 5, 9, 12]
target = 9
```

Output:
```python
4
```

## Complexity Analysis

- **Time Complexity:** O(log n) – The search space is halved in every iteration.
- **Auxiliary Space Complexity:** O(1) – Only a constant amount of extra space is used.

## Key Learnings

- Understanding the divide-and-conquer idea behind binary search.
- Initializing the low and high pointers.
- Calculating the middle index.
- Eliminating half of the search space in every iteration.
- Understanding the importance of the sorted-array property.
- Achieving O(log n) time complexity with O(1) auxiliary space.
