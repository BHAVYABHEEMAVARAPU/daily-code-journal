# Fibonacci Number – Dynamic Programming

**Difficulty:** Easy  
**Topic:** Dynamic Programming  
**Approach:** Bottom-Up DP (Tabulation)

## Problem Statement

Given an integer `n`, calculate the nth Fibonacci number.

The Fibonacci sequence is defined as:

- F(0) = 0
- F(1) = 1
- F(n) = F(n-1) + F(n-2), for n ≥ 2.

Return the nth Fibonacci number.

## Approach: Bottom-Up Dynamic Programming (Tabulation)

1. Create a DP array of size `n + 1` to store Fibonacci values.
2. Handle the base cases:
   - If `n` is 0, return 0.
   - If `n` is 1, return 1.
3. Initialize the first two positions:
   - `dp[0] = 0`
   - `dp[1] = 1`
4. Use a loop from index 2 to n.
5. Calculate each Fibonacci number using the previous two values:
   `dp[i] = dp[i-1] + dp[i-2]`
6. Return `dp[n]`.

## Python Solution

```python
class Solution:
    def fib(self, n):
        dp = [0] * (n + 1)

        if n <= 1:
            return n

        dp[0], dp[1] = 0, 1

        for i in range(2, n + 1):
            dp[i] = dp[i - 1] + dp[i - 2]

        return dp[n]
        # your code goes here
```

## Code Explanation

**1. Initialize the DP array**

```python
dp = [0] * (n + 1)
```
- Creates an array of size `n + 1`.
- Initially, all elements are set to zero.
- This array stores the Fibonacci values calculated for each index.

**2. Handle base cases**

```python
if n <= 1:
    return n
```
- If `n = 0`, returns 0.
- If `n = 1`, returns 1.
- These are the first two Fibonacci numbers.

**3. Initialize the first two values**

```python
dp[0], dp[1] = 0, 1
```
- Sets the initial Fibonacci values.
- These values are used to calculate all subsequent numbers.

**4. Calculate Fibonacci numbers using a loop**

```python
for i in range(2, n + 1):
    dp[i] = dp[i - 1] + dp[i - 2]
```
- Starts from index 2 because the first two values are already known.
- Adds the previous two Fibonacci numbers.
- Stores the result in the current DP position.
- Continues until index `n`.

**5. Return the answer**

```python
return dp[n]
```
Returns the nth Fibonacci number stored in the DP array.

## Example / Dry Run

**Input:**

```python
n = 5
```

Initial DP array:

```python
[0, 0, 0, 0, 0, 0]
```

After initialization:

```python
[0, 1, 0, 0, 0, 0]
```

| Iteration | Calculation | DP Array |
|---|---|---|
| i = 2 | dp[2] = 1 + 0 = 1 | [0, 1, 1, 0, 0, 0] |
| i = 3 | dp[3] = 1 + 1 = 2 | [0, 1, 1, 2, 0, 0] |
| i = 4 | dp[4] = 2 + 1 = 3 | [0, 1, 1, 2, 3, 0] |
| i = 5 | dp[5] = 3 + 2 = 5 | [0, 1, 1, 2, 3, 5] |

**Output:**

```python
5
```

The Fibonacci sequence is:

`0, 1, 1, 2, 3, 5`

## Complexity Analysis

**Time Complexity: O(n)**

- The loop runs from 2 to n.
- Each iteration performs a constant-time addition and assignment.
- Therefore, the overall time complexity is O(n).

**Space Complexity: O(n)**

- The DP array stores n + 1 Fibonacci values.
- Therefore, the auxiliary space complexity is O(n).

## Key Takeaway

- Dynamic Programming stores previously calculated results to avoid repeated calculations.
- Tabulation is a bottom-up approach that solves smaller subproblems first.
- Each Fibonacci number is calculated using the previous two values.
- The solution improves upon the simple recursive approach by avoiding repeated computations.

## Optimization

The space complexity can be reduced from O(n) to O(1) by storing only the previous two Fibonacci values instead of maintaining the entire DP array.
