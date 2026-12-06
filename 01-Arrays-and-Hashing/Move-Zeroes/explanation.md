
# Move Zeroes

**LeetCode Problem:** 283  
**Topic:** Arrays / Two Pointers  
**Difficulty:** Easy

## Problem

Move all zeroes in an array to the end while maintaining the relative order of non-zero elements.

The operation must be performed in-place.

## Example

Input:
```python
nums = [0, 1, 0, 3, 12]
```

Output:
```python
[1, 3, 12, 0, 0]
```

## Approach: In-Place Array Modification

1. Initialize a counter `c` to count the number of zeroes.
2. Traverse the array using a for loop.
3. If the current element is zero, increment `c`.
4. Otherwise, move the current non-zero element to index `i-c`.
5. After traversal, fill the remaining positions with zeroes.

## Dry Run

Input:
```python
[0, 1, 0, 3, 12]
```

| Element | Zero Count | Array |
|---|---:|---|
| 0 | 1 | [0, 1, 0, 3, 12] |
| 1 | 1 | [1, 1, 0, 3, 12] |
| 0 | 2 | [1, 1, 0, 3, 12] |
| 3 | 2 | [1, 3, 0, 3, 12] |
| 12 | 2 | [1, 3, 12, 3, 12] |

Fill the last two positions with zeroes.

Final Output:
```python
[1, 3, 12, 0, 0]
```

## Complexity Analysis

- **Time Complexity:** O(n) – The array is traversed twice.
- **Space Complexity:** O(1) – The array is modified in-place.

## Key Learnings

- In-place array modification.
- Counting zeroes during traversal.
- Maintaining the relative order of non-zero elements.
- Using an offset to determine the correct position.
- Avoiding the use of an additional array.
