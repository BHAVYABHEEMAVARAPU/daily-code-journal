# Two Sum II – Input Array Is Sorted

**Topic:** Two Pointers  
**Difficulty:** Medium

## Problem Understanding

We are given a sorted array of integers and a target value.

We need to find two numbers whose sum equals the target and return their indices using **1-based indexing**.

## My Approach: Two Pointers

I used two pointers:

- `l` starts at the beginning of the array.
- `r` starts at the end of the array.

I calculate the sum of the elements at both pointers and decide which pointer to move.

### Logic

1. Calculate `curr_sum = numbers[l] + numbers[r]`.
2. If the sum equals the target, return `[l+1, r+1]`.
3. If the sum is smaller than the target, move the left pointer forward.
4. If the sum is greater than the target, move the right pointer backward.
5. Continue until the two pointers meet.

### Why does this work?

The array is sorted.

- Moving the left pointer forward increases the value we consider.
- Moving the right pointer backward decreases the value we consider.

This helps us find the target without checking every possible pair.

## Complexity Analysis

- **Time Complexity:** O(n), because each pointer moves through the array at most once.
- **Auxiliary Space Complexity:** O(1), because we use only two pointers and a temporary sum variable.

## Key Takeaways

- Two pointers are especially useful for sorted arrays.
- The direction of pointer movement depends on comparing the current sum with the target.
- The problem requires 1-based indices, so I return `l+1` and `r+1`.
- This approach is more efficient than using nested loops.

## What I Learned

I practised using the sorted property of an array to make decisions instead of checking every possible pair.
