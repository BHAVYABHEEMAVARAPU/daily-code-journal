# Search Insert Position

**Problem:** Search Insert Position  
**Topic:** Binary Search / Arrays  
**Difficulty:** Easy  
**Approach:** Linear Search  
**Status:** Initial Approach Completed

## Problem Description

Given a sorted array of distinct integers and a target value, return the index if the target is found. If it is not found, return the index where it would be inserted in order.

The solution must maintain the sorted order of the array.

## My Approach – Linear Search

I solved this problem using a simple linear search.

1. Iterate through the array using a `for` loop.
2. Check whether the current element is greater than or equal to the target.
3. If the condition is satisfied, return the current index.
4. If no element satisfies the condition, return the length of the array because the target should be inserted at the end.

## Python Implementation

```python
class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        n = len(nums)
        for i in range(n):
            if nums[i] >= target:
                return i
        return len(nums)
```

## Example Walkthrough

**Example 1:**

Input:
```python
nums = [1, 3, 5, 6]
target = 5
```

Output:
```python
2
```

Explanation: The target 5 is present at index 2.

**Example 2:**

Input:
```python
nums = [1, 3, 5, 6]
target = 2
```

Output:
```python
1
```

Explanation: The target 2 is not present. It should be inserted at index 1 to maintain sorted order.

**Example 3:**

Input:
```python
nums = [1, 3, 5, 6]
target = 7
```

Output:
```python
4
```

Explanation: The target is greater than every element, so it should be inserted at the end.

## Complexity Analysis

- **Time Complexity:** O(n) – In the worst case, the algorithm traverses the entire array.
- **Auxiliary Space Complexity:** O(1) – Only a constant amount of extra space is used.

## Key Learnings

- Using linear search on a sorted array.
- Understanding how to find the correct insertion position.
- Using the condition `nums[i] >= target`.
- Understanding why `len(nums)` is returned when the target belongs at the end.
- Recognizing that a sorted array allows a more efficient binary search approach.

## Future Optimization

The current implementation uses linear search with O(n) time complexity.

Since the input array is sorted, this problem can be optimized using **Binary Search**, reducing the time complexity to O(log n).

**Next Step:** Implement the binary search approach.
