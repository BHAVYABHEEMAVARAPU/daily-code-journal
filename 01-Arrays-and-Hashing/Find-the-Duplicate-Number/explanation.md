# Find the Duplicate Number

## Problem Description

Given an array of integers containing n + 1 integers where each integer is in the range [1, n], identify the duplicate number.

The problem guarantees that there is at least one duplicate number.

## Approach: Hash Map / Frequency Counting

I solved this problem using a Python dictionary to count how many times each element appears.

### Steps

1. Initialize an empty dictionary called `freq`.
2. Traverse the array and count the frequency of every element.
3. Use the `get()` method to update dictionary values.
4. Traverse the original array again.
5. Check whether the frequency of an element is greater than 1.
6. Return the duplicate element when found.
7. Return -1 if no duplicate is found.

## Python Solution

```python
class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        freq = {}

        for num in nums:
            freq[num] = freq.get(num, 0) + 1

        for num in nums:
            if freq[num] > 1:
                return num

        return -1
```

## Example

**Input:**
```python
nums = [1, 3, 4, 2, 2]
```

**Output:**
```python
2
```

**Explanation:**

The number 2 appears twice in the array, making it the duplicate number.

## Complexity Analysis

- **Time Complexity:** O(n) – Two traversals of the array are performed.
- **Auxiliary Space Complexity:** O(n) – The dictionary stores the frequency of distinct elements.

## What I Learned

- Using dictionaries for frequency counting.
- Updating dictionary values using `get()`.
- Identifying duplicate elements through frequency comparisons.
- Traversing an array multiple times for different operations.
- Applying hashing to solve array problems.
- Understanding O(n) time and O(n) auxiliary space complexity.

## Future Optimization

Explore Floyd's Tortoise and Hare Cycle Detection Algorithm to solve this problem using O(n) time and O(1) auxiliary space.

This is my independently implemented hash map-based approach.
