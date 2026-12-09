
# Lower Bound

- **Topic:** Binary Search
- **Difficulty:** Depends on the platform
- **Approach:** Binary Search

## Problem
Find the smallest index in a sorted array where the element is greater than or equal to the given target `x`.

If no such element exists, return the length of the array.

## Approach
1. Initialize `ans` to `len(nums)` as the default answer.
2. Set `l = 0` and `h = len(nums) - 1`.
3. Calculate the middle index.
4. If `nums[mid] >= x`, store `mid` as the potential answer and search the left half.
5. Otherwise, search the right half.
6. Return the stored answer.

## Example
```python
nums = [1, 2, 4, 7]
x = 3
```

Output:
```text
2
```

Explanation: The element at index 2 is 4, which is the first element greater than or equal to 3.

## Complexity Analysis
- **Time Complexity:** O(log n)
- **Space Complexity:** O(1)

## Key Learning
- Practised binary search on a sorted array.
- Learned how to find the first position satisfying a condition.
- Understood how to narrow the search space toward the left when a valid answer is found.
