# Implement Power – GeeksforGeeks

**Difficulty:** Easy (assumed)  
**Topic:** Math / Iteration

## 1. Problem Statement

Given two numbers, `base` and `exponent`, calculate the power of the base.

In other words, calculate:

\[
base^{exponent}
\]

For example:

- Base = 2, Exponent = 3
- Answer = 2 × 2 × 2 = 8

## 2. Approach – Repeated Multiplication

We use a loop to multiply the base repeatedly.

- Start with `mul = 1`.
- If the exponent is 0 and the base is non-zero, return 1.
- Repeat multiplication while the exponent is greater than 0.
- Multiply `mul` by `base` in each iteration.
- Decrease the exponent by 1.
- Return the final multiplication result.

## 3. Code

```python
class Solution:
    def power(self, base, exponent):
        mul=1
        if exponent==0:
            if base!=0:
                return 1
        while exponent>0:
            mul*=base
            exponent-=1
        return mul
        # Your code goes here
        pass
```

## 4. Code Explanation

- `mul = 1`: Initializes the result to 1.
- `if exponent == 0:` Checks whether the exponent is zero.
- `if base != 0:` Checks whether the base is non-zero.
- `return 1`: Any non-zero number raised to the power 0 is 1.
- `while exponent > 0:` Runs the loop until the exponent becomes zero.
- `mul *= base`: Multiplies the current result by the base.
- `exponent -= 1`: Decreases the exponent after every multiplication.
- `return mul`: Returns the final calculated power.

## 5. Dry Run

**Example:** `base = 2`, `exponent = 3`

Initially:

`mul = 1`

| Step | Multiplication | mul | exponent |
|---|---|---:|---:|
| 1 | 1 × 2 | 2 | 2 |
| 2 | 2 × 2 | 4 | 1 |
| 3 | 4 × 2 | 8 | 0 |

The loop stops because the exponent becomes 0.

**Output: 8**

## 6. Complexity Analysis

Let `n` be the exponent.

- **Time Complexity:** O(n) – The loop runs once for every positive exponent value.
- **Space Complexity:** O(1) – Only one extra variable is used.

## 7. Key Takeaway

Repeated multiplication can be used to calculate powers. Multiply the base by itself until the exponent becomes zero.

**Note:** This implementation handles non-negative exponents. It does not correctly handle negative exponents. Also, the mathematical expression \(0^0\) is undefined, and the code returns 0 for that input.
