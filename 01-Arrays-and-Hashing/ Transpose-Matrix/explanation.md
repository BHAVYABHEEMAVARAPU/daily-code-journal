# Transpose Matrix – LeetCode 867

## Problem

Given a 2D integer matrix, return its transpose.

The transpose of a matrix is obtained by converting its rows into columns
and its columns into rows.

## Approach: Creating a New Matrix

1. Calculate the number of rows using `len(matrix)`.
2. Calculate the number of columns using `len(matrix[0])`.
3. Create a new matrix with dimensions `columns × rows`.
4. Traverse the original matrix using nested loops.
5. Place each element at the swapped position:
   `res[j][i] = matrix[i][j]`.
6. Return the transposed matrix.

## Python Code

```python
from typing import List

class Solution:
    def transpose(self, matrix: List[List[int]]) -> List[List[int]]:
        row = len(matrix)
        col = len(matrix[0])

        res = [[0 for _ in range(row)] for _ in range(col)]

        for i in range(row):
            for j in range(col):
                res[j][i] = matrix[i][j]

        return res
