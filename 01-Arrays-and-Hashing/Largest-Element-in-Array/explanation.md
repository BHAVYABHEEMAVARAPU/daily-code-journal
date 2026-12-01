
# Largest Element in an Array

## Problem Statement
Given an array of integers, find and return the largest element present in the array.

## Example

**Input:**
```python
nums = [3, 2, 1, 5, 2]
```

**Output:**
```text
5
```

**Explanation:**
The largest element in the array is 5.

## Approach: Linear Traversal

1. Initialize `max_num` with the first element of the array.
2. Traverse the array using a while loop.
3. Compare each element with the current maximum.
4. If the current element is greater than or equal to the maximum, update `max_num`.
5. Return `max_num` after traversing the entire array.

## Code

```python
class Solution:
    def largestElement(self, nums):
        n = len(nums)
        max_num = nums[0]
        i = 0

        while i < n:
            if nums[i] >= max_num:
                max_num = nums[i]
            i += 1

        return max_num
```

## Complexity Analysis

- **Time Complexity:** O(n) – The array is traversed once.
- **Space Complexity:** O(1) – Only a constant amount of extra space is used.

## Key Learnings

- Finding the maximum element using linear traversal.
- Initializing a maximum variable.
- Comparing and updating values during iteration.
- Understanding time and space complexity.
- Solving array problems using a single pass.

## Interview Follow-up Questions

1. Can you find the largest element without using the built-in `max()` function?
2. What is the time complexity of this approach?
3. How would you find the second largest element?
4. What happens if the array contains duplicate elements?
5. Can this problem be solved using sorting? What would its time complexity be?
