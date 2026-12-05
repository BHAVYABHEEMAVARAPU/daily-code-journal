# Score of a String – LeetCode 3110

## Problem Approach

The objective is to calculate the sum of the absolute differences between the ASCII values of every pair of adjacent characters in a string.

## Logic

1. Initialize a variable `sum` to 0 to store the total score.
2. Iterate through the string using a `for` loop from index 0 to `len(s)-2`.
3. Use the `ord()` function to convert each character into its ASCII value.
4. Calculate the absolute difference between the ASCII values of two adjacent characters using `abs()`.
5. Add each difference to the total score.
6. Return the final sum.

## Code Explanation

- `sum = 0`: Initializes the total score.
- `range(len(s)-1)`: Iterates through adjacent character pairs.
- `ord(s[i])`: Returns the ASCII value of the current character.
- `ord(s[i+1])`: Returns the ASCII value of the next character.
- `abs()`: Calculates the absolute difference.
- `sum += ...`: Adds the difference to the total score.
- `return sum`: Returns the final score.

## Example

**Input:**
```python
s = "hello"
```

**Calculation:**

| Character Pair | ASCII Values | Absolute Difference |
|---|---:|---:|
| h, e | 104, 101 | 3 |
| e, l | 101, 108 | 7 |
| l, l | 108, 108 | 0 |
| l, o | 108, 111 | 3 |

**Output:**
```text
13
```

## Complexity Analysis

- **Time Complexity:** O(n) – Each adjacent character pair is processed once.
- **Space Complexity:** O(1) – Only a constant amount of extra space is used.

## Concepts Used

- String Traversal
- ASCII Values
- `ord()` Function
- Absolute Difference
- Iteration
