
# Upper Bound

## Approach: Binary Search

The upper bound is the first index where the element is strictly greater than the target `x`.

### How it works
1. Initialize `ans` to `len(nums)` in case no element is greater than `x`.
2. Initialize the binary search boundaries.
3. Calculate the middle index.
4. If `nums[mid] > x`, store `mid` as a possible answer and search the left half.
5. Otherwise, search the right half.
6. Return the first valid index.

### Complexity Analysis
- Time Complexity: O(log n)
- Auxiliary Space Complexity: O(1)
