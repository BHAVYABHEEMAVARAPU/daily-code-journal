# Find the Error Numbers – LeetCode 645

**Difficulty:** Easy  
**Topic:** Arrays and Hashing  
**Approach:** Hash Map / Frequency Counting

## Problem Statement

You are given an array of integers from `1` to `n`. Due to an error, one number appears twice, and another number is missing.

Find the duplicate number and the missing number.

Return the answer as `[duplicate, missing]`.

## Approach: Frequency Counting Using Hash Map

1. Create an empty dictionary to store the frequency of each number.
2. Traverse the array and count how many times each number appears.
3. Traverse the array again to find the number whose frequency is greater than 1. This is the duplicate.
4. Check numbers from `1` to `n` to find the number that is absent from the dictionary. This is the missing number.
5. Return both numbers in a list.

## Python Solution

```python
class Solution:
    def findErrorNums(self, nums: list[int]) -> list[int]:
        freq = {}
        l = []

        for num in nums:
            freq[num] = freq.get(num, 0) + 1

        for num in nums:
            if freq[num] > 1:
                l.append(num)
                break

        for i in range(1, len(nums) + 1):
            if i not in freq:
                l.append(i)
                break

        return l
```

## Code Explanation

**1. Initialize dictionary and list**

```python
freq = {}
l = []
```
- `freq` stores the frequency of each number.
- `l` stores the duplicate and missing numbers.

**2. Count frequency**

```python
for num in nums:
    freq[num] = freq.get(num, 0) + 1
```
- Traverses every element.
- `get(num, 0)` returns the current frequency or 0 if the number is not present.
- Increments the frequency by 1.

**3. Find the duplicate number**

```python
for num in nums:
    if freq[num] > 1:
        l.append(num)
        break
```
- Checks each number's frequency.
- If its frequency is greater than 1, it is the duplicate.
- Adds it to the result and stops searching.

**4. Find the missing number**

```python
for i in range(1, len(nums) + 1):
    if i not in freq:
        l.append(i)
        break
```
- Checks all numbers from 1 to n.
- If a number is absent from the dictionary, it is the missing number.
- Adds it to the result.

**5. Return the result**

```python
return l
```
Returns the duplicate and missing numbers.

## Example / Dry Run

**Input:**
```python
nums = [1, 2, 2, 4]
```

Frequency dictionary:

```python
{1: 1, 2: 2, 4: 1}
```

| Number | Frequency |
|---|---:|
| 1 | 1 |
| 2 | 2 |
| 3 | Missing |
| 4 | 1 |

- Duplicate number = 2
- Missing number = 3

**Output:**
```python
[2, 3]
```

## Complexity Analysis

**Time Complexity: O(n)**

- Frequency counting takes O(n).
- Finding the duplicate takes O(n) in the worst case.
- Finding the missing number takes O(n) expected time using dictionary lookup.
- Overall: O(n).

**Space Complexity: O(n)**

- The frequency dictionary stores up to n−1 distinct numbers.
- The result list stores two numbers.
- Overall: O(n).

## Key Learnings

- Used a dictionary to count element frequencies.
- Learned how to identify duplicate elements.
- Used dictionary membership to find missing numbers.
- Practised hash map-based problem solving.
- Used `get()` to update dictionary values efficiently.

## Important Observation

Since exactly one number is duplicated and exactly one number is missing, the result always contains two elements: the duplicate first and the missing number second.
