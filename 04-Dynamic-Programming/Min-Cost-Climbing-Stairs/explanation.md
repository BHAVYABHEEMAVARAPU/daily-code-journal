# Min Cost Climbing Stairs – LeetCode 746

## Problem

Given an array `cost`, where `cost[i]` represents the cost of stepping
on the ith stair, find the minimum cost required to reach the top.

You can climb either one or two steps at a time.

## Approach: Dynamic Programming (Tabulation)

1. Calculate the number of stairs using `len(cost)`.
2. Create a DP array of size `n + 1`.
3. Initialize `dp[0]` and `dp[1]` to 0.
4. Iterate from the second step to the top.
5. Calculate the cost of reaching the current step from:
   - One step before.
   - Two steps before.
6. Store the minimum of these two costs in `dp[i]`.
7. Return `dp[n]`.

## Recurrence Relation

dp[i] = min(
    dp[i-1] + cost[i-1],
    dp[i-2] + cost[i-2]
)

## Complexity Analysis

- Time Complexity: O(n) – Each DP state is calculated once.
- Auxiliary Space Complexity: O(n) – A DP array is maintained.

## Key Learnings

- Understanding Dynamic Programming.
- Learning tabulation (Bottom-Up DP).
- Identifying overlapping subproblems.
- Understanding base cases.
- Deriving recurrence relations.
- Using the minimum function to select the optimal cost.
- Understanding one-step and two-step transitions.

## Optimization

The DP array can be replaced with two variables
to achieve O(1) auxiliary space.

## Pattern

Dynamic Programming – Minimum Cost Optimization
