# Palindrome Check

## Problem Approach

The objective is to check whether a given string reads the same forward and backward.

## Logic

1. Use Python string slicing `s[::-1]` to reverse the given string.
2. Compare the reversed string with the original string.
3. If both strings are equal, return `True`.
4. Otherwise, return `False`.

## Code Explanation

- `s[::-1]`: Reverses the string using slicing with a step of `-1`.
- `if s[::-1] == s`: Checks whether the reversed string matches the original string.
- `return True`: Executes when the string is a palindrome.
- `return False`: Executes when the string is not a palindrome.

## Example 1

**Input:**
```python
s = "madam"
```

**Output:**
```text
True
```

**Explanation:** The reversed string is `"madam"`, which is equal to the original string. Therefore, it is a palindrome.

## Example 2

**Input:**
```python
s = "hello"
```

**Output:**
```text
False
```

**Explanation:** The reversed string is `"olleh"`, which is not equal to the original string.

## Complexity Analysis

- **Time Complexity:** O(n) – Reversing and comparing the string takes linear time.
- **Space Complexity:** O(n) – Reversing the string creates a new string.

## Concepts Used

- String Manipulation
- String Slicing
- String Reversal
- Conditional Statements
- Palindrome Checking
