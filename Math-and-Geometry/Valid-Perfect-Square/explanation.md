# Valid Perfect Square – LeetCode 367

**Difficulty:** Easy  
**Topic:** Math  
**Approach:** Square Root and Integer Square Root

## Problem Statement

Given a positive integer `num`, determine whether it is a perfect square.

A perfect square is an integer that can be expressed as the square of another integer.

Return `True` if `num` is a perfect square; otherwise, return `False`.

## Approach: Square Root Comparison

1. Import the `math` module to use the integer square root function.
2. Calculate the square root of `num` using the exponent operator `**0.5`.
3. Calculate the integer square root using `math.isqrt(num)`.
4. Convert the integer square root into an integer using `int()`.
5. Compare both values.
6. If they are equal, return `True`; otherwise, return `False`.

## Python Solution

```python
import math

class Solution:
    def isPerfectSquare(self, num: int) -> bool:
        n = num**0.5
        return n == int(math.isqrt(num))
```

## Code Explanation

**1. Import the math module**

```python
import math
```
- Imports Python's built-in math module.
- Provides mathematical functions, including `isqrt()`.

**2. Calculate the square root**

```python
n = num**0.5
```
- Uses the exponent operator `**`.
- Raising a number to the power of `0.5` calculates its square root.
- Stores the result in `n` as a floating-point value.

**3. Calculate and compare the integer square root**

```python
return n == int(math.isqrt(num))
```
- `math.isqrt(num)` calculates the floor of the square root using integer arithmetic.
- `int()` converts the result to an integer (it is already an integer).
- Compares the calculated square root with the integer square root.
- Returns `True` if both values are equal; otherwise, returns `False`.

## Example / Dry Run

**Example 1:**

Input:

```python
num = 16
```

Calculations:

```python
n = 16**0.5
n = 4.0

math.isqrt(16) = 4
int(4) = 4
```

Comparison:

```python
4.0 == 4
```

Output:

```python
True
```

**Example 2:**

Input:

```python
num = 14
```

Calculations:

```python
n = 14**0.5
n = 3.741657...

math.isqrt(14) = 3
int(3) = 3
```

Comparison:

```python
3.741657... == 3
```

Output:

```python
False
```

## Complexity Analysis

**Time Complexity:**

- Calculating the floating-point square root takes O(1) under the usual fixed-precision model.
- `math.isqrt()` uses an integer square root algorithm, with complexity dependent on the number of bits in the input.
- For a b-bit integer, integer square root takes approximately O(log b) arithmetic iterations.
- For typical fixed-width integer inputs, this is effectively constant time.

**Space Complexity: O(1)**

- Only a constant number of variables are used.
- No additional data structures are created.

## Key Takeaways

- A perfect square has an integer square root.
- `**0.5` calculates a floating-point square root.
- `math.isqrt()` calculates the integer square root without floating-point arithmetic.
- Comparing the square root with its integer value helps identify perfect squares.
- Integer arithmetic is generally preferable when exactness matters.
