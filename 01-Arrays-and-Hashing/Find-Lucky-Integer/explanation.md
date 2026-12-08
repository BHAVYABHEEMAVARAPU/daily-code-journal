
# Find Lucky Integer in an Array

## Problem
Given an array of integers, find the largest lucky integer.

A lucky integer is an integer whose frequency in the array is equal to its value.

If no lucky integer exists, return -1.

**Problem:** [LeetCode 1394 – Find Lucky Integer in an Array](https://leetcode.com/problems/find-lucky-in-an-array/)

## Approach: Hash Map / Frequency Counting

1. Initialize a dictionary to store the frequency of each number.
2. Traverse the array and count the occurrences of every number.
3. Traverse the array again and check whether the frequency of a number equals the number itself.
4. Update the largest lucky integer found.
5. Return -1 if no lucky integer exists.

## Code Explanation

- `freq = {}` creates a dictionary to store element frequencies.
- `freq.get(num, 0) + 1` increments the frequency of each number.
- `freq[num] == num` checks whether the number is lucky.
- `max(num, lar)` maintains the largest lucky integer.
- `return lar` returns the answer.

## Example

**Input:**
```python
arr = [2, 2, 3, 4]
```

**Frequencies:**
- 2 occurs 2 times.
- 3 occurs 1 time.
- 4 occurs 1 time.

Since the frequency of 2 equals its value, 2 is a lucky integer.

**Output:**
```python
2
```

## Complexity Analysis

- **Time Complexity:** O(n) – Two traversals of the array.
- **Space Complexity:** O(n) – Dictionary stores element frequencies.

## Concepts Used

- Arrays
- Hash Maps
- Dictionaries
- Frequency Counting
- Dictionary `get()` Method
- Maximum Value Tracking

## Possible Optimization

The second loop can iterate over `freq.items()` instead of traversing the original array again. This avoids checking duplicate array elements repeatedly.
