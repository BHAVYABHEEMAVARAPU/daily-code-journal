
# Add Digits

**Problem:** LeetCode 258

**Difficulty:** Easy

## Problem Statement
Given an integer, repeatedly add all its digits until the result contains only one digit. Return that single-digit number.

## Example

**Input:**
```python
num = 38
```

**Output:**
```text
2
```

**Explanation:**
3 + 8 = 11

1 + 1 = 2

## Approach: Repeated Digit Sum

1. Check whether the number has more than one digit.
2. Initialize a variable to store the digit sum.
3. Extract each digit using modulo 10.
4. Add the extracted digit to the sum.
5. Remove the last digit using integer division by 10.
6. Replace the original number with the calculated sum.
7. Repeat until a single digit remains.

## Complexity Analysis

- Time Complexity: O(log n), where n is the input number.
- Space Complexity: O(1).

## Key Learnings

- Extracting digits using modulo.
- Removing digits using integer division.
- Repeated digit summation.
- Using nested while loops.
- Understanding mathematical number manipulation.

## Next Improvement

Explore the Digital Root formula to solve the problem in O(1) time.
