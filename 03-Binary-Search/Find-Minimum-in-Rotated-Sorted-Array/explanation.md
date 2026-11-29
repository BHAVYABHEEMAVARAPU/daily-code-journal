
# Find Minimum in Rotated Sorted Array

**LeetCode:** 153  
**Difficulty:** Medium  
**Topic:** Binary Search  
**Day:** 15

## Problem

Given an array of distinct integers that was originally sorted in ascending order and then rotated at an unknown pivot, return the minimum element.

The algorithm must run in O(log n) time.

## Approach: Binary Search

Instead of searching through the entire array, we use binary search to eliminate half of the search space in every iteration.

We maintain two pointers:

- `l`: Left boundary.
- `r`: Right boundary.

At each iteration:

1. Calculate the middle index.
2. Compare `nums[mid]` with `nums[r]`.
3. If `nums[mid] > nums[r]`, the minimum must be in the right half. Move `l = mid + 1`.
4. Otherwise, the minimum lies at `mid` or somewhere in the left half. Move `r = mid`.
5. Continue until `l == r`.

The remaining index contains the minimum element.

## Python Solution

```python
class Solution:
    def findMin(self, nums: list[int]) -> int:
        l, r = 0, len(nums) - 1

        while l < r:
            mid = (l + r) // 2

            if nums[mid] > nums[r]:
                l = mid + 1
            else:
                r = mid

        return nums[l]
```

## Example Walkthrough

Input:

```python
nums = [4, 5, 6, 7, 0, 1, 2]
```

| Iteration | l | mid | r | Decision |
|---|---:|---:|---:|---|
| 1 | 0 | 3 | 6 | 7 > 2, move left pointer |
| 2 | 4 | 5 | 6 | 1 <= 2, move right pointer |
| 3 | 4 | 4 | 5 | 0 <= 1, move right pointer |

Now `l == r == 4`.

Output:

```python
0
```

## Complexity Analysis

- **Time Complexity:** O(log n) — the search space is halved in every iteration.
- **Space Complexity:** O(1) — only a constant number of variables are used.

## Key Learning

The important observation is that comparing the middle element with the rightmost element helps identify which half contains the minimum.

This problem demonstrates how binary search can be applied beyond finding a specific target in a sorted array.
