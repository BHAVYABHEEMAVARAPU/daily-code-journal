# Find Peak Element

## Problem Description

Given an array of integers, find a peak element and return its index.

A peak element is an element that is strictly greater than its adjacent elements.

For the first and last elements, only one adjacent element needs to be considered.

## Approach: Brute Force / Linear Traversal

I used a linear traversal approach to find a peak element.

### Steps

1. Calculate the length of the array.
2. Handle edge cases:
   - If the array is empty, return -1.
   - If the array contains only one element, return index 0.
3. Traverse the array using a for loop.
4. For the first element, compare it with the next element.
5. For the last element, compare it with the previous element.
6. For every middle element, check whether it is greater than both its previous and next elements.
7. Return the index as soon as a peak is found.
8. If no peak is found, return -1.

## Python Solution

```python
class Solution:
    def findPeakElement(self, arr):
        n = len(arr)
        if n == 0:
            return -1
        if n == 1:
            return 0

        for i in range(n):
            if i == 0:
                if arr[0] > arr[1]:
                    return 0
            elif i == n - 1:
                if arr[n - 1] > arr[n - 2]:
                    return n - 1
            else:
                if arr[i] > arr[i - 1] and arr[i] > arr[i + 1]:
                    return i

        return -1
```

## Example

**Input:**
```python
arr = [1, 2, 3, 1]
```

**Output:**
```python
2
```

**Explanation:**

The element 3 is greater than its adjacent elements 2 and 1. Therefore, its index 2 is returned.

## Complexity Analysis

- **Time Complexity:** O(n) – In the worst case, the entire array is traversed.
- **Auxiliary Space Complexity:** O(1) – Only a few variables are used.

## What I Learned

- Identifying peak elements in an array.
- Handling first and last array elements separately.
- Comparing an element with its adjacent elements.
- Using linear traversal to find a required element.
- Handling edge cases such as empty arrays and single-element arrays.
- Understanding the difference between brute-force traversal and binary search.

## Future Optimization

This problem can also be solved using binary search in O(log n) time by comparing the middle element with its next element and narrowing the search interval.

This is my initial linear-search approach.
