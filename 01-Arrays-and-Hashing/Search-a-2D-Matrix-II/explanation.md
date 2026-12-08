
# Search a 2D Matrix II

## Problem
Given an m × n matrix in which each row and each column is sorted in ascending order, determine whether a target value exists in the matrix.

Return `True` if the target is found; otherwise, return `False`.

**Problem:** [LeetCode 240 – Search a 2D Matrix II](https://leetcode.com/problems/search-a-2d-matrix-ii/)

## Approach: Brute Force / Matrix Traversal

1. Traverse every row of the matrix using an outer loop.
2. Traverse every column using an inner loop.
3. Compare each matrix element with the target.
4. If the element matches the target, immediately return `True`.
5. If the entire matrix is traversed without finding the target, return `False`.

## Code Explanation

- `len(matrix)` calculates the number of rows.
- `len(matrix[0])` calculates the number of columns.
- `matrix[i][j]` accesses an individual matrix element.
- `matrix[i][j] == target` checks whether the current element matches the target.
- `return True` stops execution immediately when the target is found.
- `return False` executes when no matching element exists.

## Example

**Input:**
```python
matrix = [
    [1, 4, 7, 11],
    [2, 5, 8, 12],
    [3, 6, 9, 16],
    [10, 13, 14, 17]
]

target = 5
```

The algorithm traverses the matrix and finds 5 at position `[1][1]`.

**Output:**
```python
True
```

## Complexity Analysis

Let:
- m = number of rows
- n = number of columns

- **Time Complexity:** O(m × n) – In the worst case, every matrix element is visited.
- **Auxiliary Space Complexity:** O(1) – No additional data structure is used.

## Concepts Used

- Two-Dimensional Arrays
- Matrix Traversal
- Nested Loops
- Row and Column Indexing
- Linear Search
- Conditional Statements
- Boolean Return Values

## Possible Optimization: Staircase Search

Since the matrix is sorted row-wise and column-wise, we can avoid checking every element.

Start from the top-right corner:

1. If the current element equals the target, return `True`.
2. If the current element is greater than the target, move left.
3. If the current element is smaller than the target, move down.
4. Continue until the target is found or the search boundaries are crossed.

**Optimized Complexity:**
- Time Complexity: O(m + n)
- Auxiliary Space Complexity: O(1)

This approach uses the sorted properties of the matrix to eliminate an entire row or column at each step.
