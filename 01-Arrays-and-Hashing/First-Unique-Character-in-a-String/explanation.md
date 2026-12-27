# First Unique Character in a String – LeetCode 387

**Difficulty:** Easy  
**Topic:** Strings and Hashing  
**Approach:** Hash Map / Frequency Counting

## Problem Statement

Given a string `s`, find the first non-repeating character and return its index.

If no unique character exists, return `-1`.

## Approach: Hash Map / Frequency Counting

1. Convert the string into a list using `list(s)`.
2. Create an empty dictionary to store character frequencies.
3. Traverse the string and count the occurrences of each character.
4. Traverse the string again to find the first character whose frequency is exactly 1.
5. Store that character in `k`.
6. Traverse the list to find its index and return it.
7. If no unique character is found, return `-1`.

## Python Solution

```python
class Solution:
    def firstUniqChar(self, s: str) -> int:
        l = list(s)
        k = ''
        freq = {}

        for ch in s:
            freq[ch] = freq.get(ch, 0) + 1

        for ch in s:
            if freq[ch] == 1:
                k = ch
                break

        for i in range(len(l)):
            if l[i] == k:
                return i

        return -1
```

## Code Explanation

**1. Convert the string into a list**

```python
l = list(s)
```
- Converts the given string into a list of characters.
- This list is used later to find the index of the unique character.

**2. Initialize variables**

```python
k = ''
freq = {}
```
- `k` stores the first non-repeating character.
- `freq` stores the frequency of each character.

**3. Count character frequencies**

```python
for ch in s:
    freq[ch] = freq.get(ch, 0) + 1
```
- Iterates through every character in the string.
- `freq.get(ch, 0)` returns the existing count or 0 if the character is not present.
- Increments the frequency of each character.

**4. Find the first unique character**

```python
for ch in s:
    if freq[ch] == 1:
        k = ch
        break
```
- Traverses the string in its original order.
- Checks whether each character appears exactly once.
- Stores the first unique character in `k`.
- Uses `break` to stop after finding it.

**5. Find the index of the unique character**

```python
for i in range(len(l)):
    if l[i] == k:
        return i
```
- Traverses the character list using indices.
- Compares each character with `k`.
- Returns the index when a match is found.

**6. Return -1 if no unique character exists**

```python
return -1
```
- If no non-repeating character is found, the function returns `-1`.

## Example / Dry Run

**Input:**

```python
s = "leetcode"
```

**Frequency dictionary:**

```python
{
    'l': 1,
    'e': 3,
    't': 1,
    'c': 1,
    'o': 1,
    'd': 1
}
```

**Finding the first unique character:**

- `l` → Frequency is 1.
- Therefore, `k = 'l'`.
- The loop stops using `break`.

**Finding its index:**

| Index | Character |
|---|---|
| 0 | l |
| 1 | e |
| 2 | e |
| 3 | t |
| 4 | c |
| 5 | o |
| 6 | d |
| 7 | e |

The character `'l'` is found at index `0`.

**Output:**

```python
0
```

## Complexity Analysis

**Time Complexity: O(n)**

- Converting the string into a list takes O(n).
- Counting character frequencies takes O(n).
- Finding the first unique character takes O(n) in the worst case.
- Finding its index takes O(n) in the worst case.
- Overall time complexity is O(n).

**Space Complexity: O(n)**

- The character list requires O(n) space.
- The frequency dictionary requires O(1) space for a fixed character set, or O(k) for k distinct characters.
- Overall space complexity is O(n).

## Key Takeaway

Frequency counting helps identify non-repeating characters, while traversing the original string preserves the character order and helps find the index of the first unique character.
