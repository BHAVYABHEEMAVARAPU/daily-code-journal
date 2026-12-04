
# Majority Element II

**Problem:** LeetCode 229

**Difficulty:** Medium

## Problem Statement

Find all elements that appear more than floor(n/3) times in an array.

## Approach: Hash Map / Frequency Counting

1. Create an empty dictionary to store frequencies.
2. Count the occurrences of every element.
3. Calculate the threshold using n // 3.
4. Traverse the array again.
5. Add elements whose frequency exceeds the threshold to a set.
6. Return the set as a list.

## Complexity Analysis

- Time Complexity: O(n).
- Space Complexity: O(n).

## Key Learnings

- Using dictionaries for frequency counting.
- Applying the get() method.
- Understanding the n // 3 threshold.
- Using sets to avoid duplicate results.
- Identifying multiple majority elements.
