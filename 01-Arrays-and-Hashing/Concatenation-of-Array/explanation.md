
# Concatenation of Array

**Problem:** LeetCode 1929

**Difficulty:** Easy

## Problem Statement
Given an integer array nums of length n, create an array ans of length 2n where ans[i] = nums[i] and ans[i + n] = nums[i].

## Example

**Input:**
```python
nums = [1, 2, 1]
```

**Output:**
```python
[1, 2, 1, 1, 2, 1]
```

## Approach: Array Concatenation

1. Create an empty list.
2. Concatenate the original array with itself using the + operator.
3. Return the resulting array.

## Complexity Analysis

- Time Complexity: O(n).
- Space Complexity: O(n) for the resulting array.

## Key Learnings

- Understanding array concatenation.
- Using Python list operations.
- Creating a new array from an existing array.
- Understanding list addition.
- Analysing time and space complexity.

## Next Improvement

Explore array concatenation using loops and list extension.
