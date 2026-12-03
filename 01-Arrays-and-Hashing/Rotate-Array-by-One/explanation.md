
# Rotate Array by One

**Platform:** GeeksforGeeks

**Difficulty:** Easy

## Problem Statement
Given an array, rotate the elements to the left by one position.

## Example

**Input:**
```python
nums = [1, 2, 3, 4, 5]
```

**Output:**
```python
[2, 3, 4, 5, 1]
```

## Approach: Temporary Variable and Linear Traversal

1. Store the first element in a temporary variable.
2. Traverse the array from the first index to the last.
3. Replace each element with the next element.
4. Place the stored first element at the last position.
5. Return the modified array.

## Complexity Analysis

- Time Complexity: O(n).
- Space Complexity: O(1) auxiliary space.

## Key Learnings

- Understanding array rotation.
- Using a temporary variable to preserve an element.
- Updating array elements using indexing.
- Performing in-place array modifications.
- Understanding linear traversal.
- Achieving O(1) auxiliary space.

## Next Improvement

Explore right rotation by one position and rotation by k positions.
