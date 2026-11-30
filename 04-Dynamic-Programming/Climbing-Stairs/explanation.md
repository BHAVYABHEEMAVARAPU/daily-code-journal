
# Climbing Stairs

**LeetCode:** 70  
**Difficulty:** Easy  
**Topic:** Dynamic Programming  
**Day:** 16

## Problem

You are climbing a staircase with `n` steps.

Each time, you can either climb 1 step or 2 steps.

Determine the number of distinct ways to reach the top of the staircase.

## Approach: Dynamic Programming (Tabulation)

We use Bottom-Up Dynamic Programming to solve the problem.

The key observation is that to reach step `i`, we can either:

- Come from step `i - 1` by taking 1 step.
- Come from step `i - 2` by taking 2 steps.

Therefore, the recurrence relation is:

`dp[i] = dp[i - 1] + dp[i - 2]`

### Base Cases

- `dp[0] = 1`: There is one way to stay at the starting position.
- `dp[1] = 1`: There is one way to reach the first step.

### Algorithm

1. Create a DP array of size `n + 1`.
2. Initialize the base cases.
3. Iterate from step 2 to n.
4. Calculate the number of ways using the previous two states.
5. Return `dp[n]`.

## Python Solution

```python
class Solution:
    def climbStairs(self, n: int) -> int:
        dp = [0] * (n + 1)

        if n <= 1:
            return 1

        dp[0], dp[1] = 1, 1

        for i in range(2, n + 1):
            dp[i] = dp[i - 1] + dp[i - 2]

        return dp[n]
```

## Example Walkthrough

**Input:**

```python
n = 5
```

The DP array is calculated as follows:

| Step | Number of Ways |
|---|---:|
| 0 | 1 |
| 1 | 1 |
| 2 | 2 |
| 3 | 3 |
| 4 | 5 |
| 5 | 8 |

**Output:**

```python
8
```

There are 8 distinct ways to climb 5 steps.

## Complexity Analysis

- **Time Complexity:** O(n) – We iterate through the staircase once.
- **Space Complexity:** O(n) – We maintain a DP array of size n + 1.

## Key Learnings

- Understanding the fundamentals of Dynamic Programming.
- Identifying overlapping subproblems.
- Deriving recurrence relations.
- Implementing Bottom-Up DP using tabulation.
- Using previously calculated results to avoid repeated computations.
- Understanding the relationship between Climbing Stairs and the Fibonacci sequence.

## Next Improvement

Optimize the solution to O(1) auxiliary space by maintaining only the previous two values instead of storing the entire DP array.
