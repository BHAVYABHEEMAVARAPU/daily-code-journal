# Majority Element

## Problem Description

Given an array of integers, find the majority element.

A majority element is an element that appears more than `n // 2` times, where `n` is the length of the array.

## Approach: Hash Map / Frequency Counting

I solved this problem using a Python dictionary to count the frequency of each element.

### Steps

1. Initialize an empty dictionary to store element frequencies.
2. Calculate half the length of the array using integer division.
3. Traverse the array and update the frequency of each element using `get()`.
4. Traverse the frequency dictionary.
5. Check whether any element appears more than half the length of the array.
6. Return the majority element when found.

## Python Solution

```python
class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        freq = {}
        m = len(nums) // 2

        for num in nums:
            freq[num] = freq.get(num, 0) + 1

        for num in freq:
            if freq[num] > m:
                return num

        return -1
```

## Example

**Input:**
```python
nums = [2, 2, 1, 1, 1, 2, 2]
```

**Output:**
```python
2
```

**Explanation:**

The element `2` appears 4 times in an array of length 7.

Since 4 is greater than 7 // 2, the majority element is 2.

## Complexity Analysis

- **Time Complexity:** O(n) – The array is traversed to calculate frequencies, followed by a traversal of the frequency dictionary.
- **Auxiliary Space Complexity:** O(n) – The dictionary stores the frequencies of distinct elements.

## What I Learned

- Using dictionaries for frequency counting.
- Updating dictionary values using `get()`.
- Understanding the majority element condition.
- Applying integer division to calculate half the array length.
- Traversing dictionary keys and accessing their corresponding values.
- Solving an array problem using hashing independently.

## Future Optimization

Explore the Boyer-Moore Voting Algorithm to solve the problem using O(n) time and O(1) auxiliary space.

This solution represents my independently implemented frequency-counting approach.
