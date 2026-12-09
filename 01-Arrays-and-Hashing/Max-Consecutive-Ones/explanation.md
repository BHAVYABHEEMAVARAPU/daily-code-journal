
# Max Consecutive Ones

**Problem:** LeetCode 485

**Difficulty:** Easy

**Topic:** Arrays

## Approach: Linear Traversal

1. Initialize `con` to store the maximum consecutive ones.
2. Initialize `c` to count the current consecutive ones.
3. Traverse the array using a loop.
4. If the current element is `1`, increment `c`.
5. Update `con` using `max(con, c)`.
6. If the current element is `0`, reset `c` to zero.
7. Return `con`.

## Example

Input:
`nums = [1, 1, 0, 1, 1, 1]`

Output:
`3`

Explanation:
The longest consecutive sequence of ones is `[1, 1, 1]`.

## Complexity Analysis

- **Time Complexity:** O(n) – The array is traversed once.
- **Space Complexity:** O(1) – Only two variables are used.

## Key Learnings

- Consecutive element counting.
- Linear array traversal.
- Maintaining a running count.
- Resetting a counter when a condition breaks.
- Using `max()` to track the maximum value.
