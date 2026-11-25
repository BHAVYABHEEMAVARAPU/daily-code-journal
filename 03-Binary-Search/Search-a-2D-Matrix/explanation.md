# Search a 2D Matrix

**Problem:** Search a 2D Matrix  
**Topic:** Arrays / Matrix / Binary Search  
**Difficulty:** Medium  
**Approach:** Brute Force – Nested Loops  
**Status:** Initial Approach Completed

## Problem Description

Given an `m × n` matrix of integers and a target value, determine whether the target exists in the matrix.

The matrix has the following properties:

- Integers in each row are sorted in ascending order.
- The first integer of each row is greater than the last integer of the previous row.

Return `True` if the target exists; otherwise, return `False`.

## My Approach – Brute Force

I solved this problem using nested loops to traverse the matrix.

1. Calculate the number of rows using `len(matrix)`.
2. Calculate the number of columns using `len(matrix[0])`.
3. Use an outer `for` loop to traverse each row.
4. Use an inner `for` loop to traverse every element in the current row.
5. Compare each element with the target.
6. If the target is found, immediately return `True`.
7. If the complete matrix is traversed without finding the target, return `False`.

## Python Implementation

```python
class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rl = len(matrix)
        cl = len(matrix[0])

        for i in range(0, rl):
            for j in range(0, cl):
                if matrix[i][j] == target:
                    return True

        return False
```

## Example Walkthrough

**Input:**

```python
matrix = [
    [1, 3, 5, 7],
    [10, 11, 16, 20],
    [23, 30, 34, 60]
]
target = 3
```

**Output:**

```python
True
```

**Explanation:**

- The outer loop traverses the rows.
- The inner loop checks the elements in each row.
- When `matrix[0][1]` equals `3`, the function immediately returns `True`.

**Another Example:**

```python
matrix = [
    [1, 3, 5, 7],
    [10, 11, 16, 20],
    [23, 30, 34, 60]
]
target = 13
```

Output:

```python
False
```

The target does not exist in the matrix, so the function returns `False` after checking all elements.

## Complexity Analysis

Let:
- `m` = number of rows.
- `n` = number of columns.

- **Time Complexity:** O(m × n) – In the worst case, every element is visited.
- **Auxiliary Space Complexity:** O(1) – Only a constant amount of extra space is used.

## Key Learnings

- Understanding two-dimensional arrays and matrices.
- Accessing matrix elements using `matrix[i][j]`.
- Using nested loops to traverse rows and columns.
- Understanding row and column indices.
- Returning immediately when the target is found.
- Understanding brute-force matrix searching.
- Recognizing how sorted matrix properties can help optimize searching.

## Future Optimization

Since the matrix follows a sorted order, this problem can be optimized using binary search.

The matrix can be treated as a single sorted one-dimensional array, allowing binary search to achieve:

- **Time Complexity:** O(log(m × n))
- **Auxiliary Space Complexity:** O(1)

**Next Step:** Implement binary search by converting the middle index into its corresponding row and column positions.
