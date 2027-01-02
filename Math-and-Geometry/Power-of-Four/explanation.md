# Power of Four – LeetCode 342

**Difficulty:** Easy  
**Topic:** Math / Bit Manipulation

## 1. Problem Statement

Given an integer `n`, determine whether it is a power of four.

A number is a power of four if it can be expressed as:

\[
n = 4^k
\]

where `k` is a non-negative integer.

Return `True` if it is a power of four; otherwise, return `False`.

## 2. Approach – Repeated Division

We repeatedly divide the number by 4.

- If `n` is less than or equal to 0, return `False`.
- While `n` is divisible by 4, divide it by 4.
- After division, if the remaining number is 1, it is a power of four.
- Otherwise, return `False`.

## 3. Code

```python
class Solution:
    def isPowerOfFour(self, n: int) -> bool:
        if n<=0:
            return False
        while n%4==0:
            n//=4
        return n==1
```

## 4. Code Explanation

- `if n <= 0:` Checks whether the number is zero or negative.
- `return False`: Such numbers cannot be powers of four.
- `while n % 4 == 0:` Checks whether the number is completely divisible by 4.
- `n //= 4`: Divides the number by 4 using integer division.
- `return n == 1`: Checks whether the final number is exactly 1.

## 5. Dry Run

**Example:** `n = 64`

| Step | n | Operation |
|---|---:|---|
| 1 | 64 | 64 % 4 == 0, divide by 4 |
| 2 | 16 | 16 % 4 == 0, divide by 4 |
| 3 | 4 | 4 % 4 == 0, divide by 4 |
| 4 | 1 | Not divisible by 4 anymore |

Now `n == 1`, so the answer is:

**Output: True**

## 6. Complexity Analysis

- **Time Complexity:** O(log₄ n) – We divide the number by 4 in every iteration.
- **Space Complexity:** O(1) – We use only a constant amount of extra space.

## 7. Key Takeaway

Repeatedly divide the number by 4. If the final result is 1, the number is a power of four.
