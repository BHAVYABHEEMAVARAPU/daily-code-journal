# Kth Distinct String in an Array – LeetCode 2053

## Problem Statement

Given an array of strings `arr` and an integer `k`, find the kth distinct string in the array.

A distinct string is a string that appears exactly once in the array.

The answer should follow the original order of the array.

If there are fewer than `k` distinct strings, return an empty string `""`.

## Approach: Hash Map (Frequency Counting)

We use a dictionary to count how many times each word appears.

### Steps

1. Create an empty dictionary `freq` to store the frequency of each word.
2. Traverse the array and count the occurrences of every word.
3. Traverse the array again in its original order.
4. Check whether the frequency of each word is equal to 1.
5. If the word is distinct, increment the counter `l`.
6. When `l` becomes equal to `k`, return that word.
7. If no kth distinct word is found, return an empty string `""`.

## Python Code

```python
class Solution:
    def kthDistinct(self, arr: List[str], k: int) -> str:
        freq={}
        l=1
        for word in arr:
            freq[word]=freq.get(word,0)+1
        for word in arr:
            if freq[word]==1:
                if l==k:
                    return word
                else:
                    l+=1
        return ""
```

## Code Explanation

- `freq = {}` – Creates an empty dictionary to store word frequencies.
- `l = 1` – Initializes the counter for distinct words.
- `for word in arr:` – Traverses the array to count each word.
- `freq[word] = freq.get(word, 0) + 1` – Increases the frequency of the current word by 1.
- `for word in arr:` – Traverses the array again in its original order.
- `if freq[word] == 1:` – Checks whether the word appears only once.
- `if l == k:` – Checks whether the current distinct word is the kth distinct word.
- `return word` – Returns the required word.
- `l += 1` – Increases the distinct word counter.
- `return ""` – Returns an empty string if the kth distinct word does not exist.

## Dry Run

**Input:**

```python
arr = ["d", "b", "c", "b", "c", "a"]
k = 2
```

**Step 1: Count frequencies**

```python
freq = {
    "d": 1,
    "b": 2,
    "c": 2,
    "a": 1
}
```

**Step 2: Find the distinct words**

| Word | Frequency | Action |
|---|---:|---|
| d | 1 | 1st distinct word |
| b | 2 | Skip |
| c | 2 | Skip |
| b | 2 | Skip |
| c | 2 | Skip |
| a | 1 | 2nd distinct word |

Since `k = 2`, the answer is:

```python
"a"
```

## Complexity Analysis

**Time Complexity: O(n)**

- First traversal counts the frequency of all words.
- Second traversal finds the kth distinct word.
- Both traversals take O(n) time.

**Space Complexity: O(n)**

- The dictionary stores the frequency of the words.
- In the worst case, all words are different.

## Key Takeaway

A hash map helps count the frequency of elements efficiently. By traversing the array again, we can find distinct elements while maintaining their original order.
