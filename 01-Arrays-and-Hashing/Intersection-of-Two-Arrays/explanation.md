
# Intersection of Two Arrays

## Problem
Given two arrays, find the elements that are present in both arrays.

The implementation compares elements from both arrays and records matching elements.

**Platform:** To be confirmed.

## Approach: Brute Force / Nested Loops

1. Initialize an empty list to store the intersection.
2. Traverse the first array using an outer loop.
3. For each element, traverse the second array using an inner loop.
4. Compare the current elements of both arrays.
5. If a match is found:
   - Append the matching element to the result list.
   - Replace the matched element in `nums2` with `None`.
   - Break the inner loop to avoid reusing that matched element.
6. Return the result list.

## Code Explanation

- `l = []` creates an empty list to store matching elements.
- The outer loop traverses `nums1`.
- The inner loop traverses `nums2`.
- `nums1[i] == nums2[j]` checks whether two elements match.
- `l.append(nums1[i])` adds the matching element to the result.
- `nums2[j] = None` marks the matched element as used.
- `break` stops the inner loop after finding a match.
- `return l` returns the intersection.

## Example

**Input:**
```python
nums1 = [1, 2, 2, 3]
nums2 = [2, 2, 4]
```

**Matching elements:**
- The first 2 in `nums1` matches the first 2 in `nums2`.
- The second 2 in `nums1` matches the second 2 in `nums2`.
- The remaining elements have no matches.

**Output:**
```python
[2, 2]
```

## Complexity Analysis

Let:
- m = length of `nums1`
- n = length of `nums2`

- **Time Complexity:** O(m × n) – Nested loops compare elements from both arrays.
- **Auxiliary Space Complexity:** O(1) – Excluding the result list.
- **Result Space:** O(min(m, n)) in the worst case.

## Concepts Used

- Arrays
- Nested Loops
- Element Comparison
- List Operations
- In-place Modification
- Duplicate Handling

## Important Observation

This implementation finds the intersection while preserving duplicate matches, similar to the behaviour required by Intersection of Two Arrays II (LeetCode 350).

It modifies `nums2` directly by replacing matched values with `None`.

If the intended problem is Intersection of Two Arrays (LeetCode 349), the expected result contains only unique elements. In that case, a set-based approach is more appropriate.

## Possible Optimization

Use a frequency dictionary or hash map to reduce the time complexity to O(m + n) on average, depending on the required intersection behaviour.
