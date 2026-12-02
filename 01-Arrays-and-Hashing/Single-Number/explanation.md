# Single Number

**Problem:** LeetCode 136

**Difficulty:** Easy

## Approach: Hash Map / Frequency Counting

1. Create an empty dictionary.
2. Traverse the array and count the frequency of each element.
3. Traverse the array again.
4. Return the element whose frequency is exactly one.

## Complexity Analysis

- Time Complexity: O(n)
- Space Complexity: O(n)

## Key Learnings

- Dictionary frequency counting.
- Using get() to update frequencies.
- Identifying unique elements.
- Two-pass array traversal.
- Understanding XOR optimization.

## Next Improvement

Solve using XOR with O(n) time and O(1) auxiliary space.
