
# House Robber

**LeetCode:** 198  
**Difficulty:** Medium  
**Topic:** Dynamic Programming  
**Day:** 17

## Problem

You are a professional robber planning to rob houses along a street.

Each house contains a certain amount of money. The only restriction is that you cannot rob two adjacent houses because the security system will alert the police.

Given an integer array `nums`, return the maximum amount of money you can rob without alerting the police.

## Approach: Dynamic Programming (Space Optimization)

We use Bottom-Up Dynamic Programming with two variables instead of maintaining a complete DP array.

At every house, we have two choices:

1. Rob the current house: Add its money to the maximum amount obtained before the previous house.
2. Skip the current house: Keep the maximum amount obtained up to the previous house.

The recurrence relation is:

`current = max(num + rob1, rob2)`

### Variables

- `rob1`: Maximum money accumulated up to the house before the previous house.
- `rob2`: Maximum money accumulated up to the previous house.
- `temp`: Maximum money after considering the current house.

### Algorithm

1. Initialize `rob1` and `rob2` to zero.
2. Iterate through every house.
3. Calculate the maximum money by either robbing or skipping the current house.
4. Update the two variables to maintain the previous states.
5. Return `rob2`.

## Python Solution

```python
from typing import List

class Solution:
    def rob(self, nums: List[int]) -> int:
        rob1, rob2 = 0, 0

        for num in nums:
            temp = max(num + rob1, rob2)
            rob1 = rob2
            rob2 = temp

        return rob2
```

## Example Walkthrough

**Input:**

```python
nums = [2, 7, 9, 3, 1]
```

| House | Money | rob1 | rob2 | Maximum |
|---|---:|---:|---:|---:|
| 1 | 2 | 0 | 2 | 2 |
| 2 | 7 | 2 | 7 | 7 |
| 3 | 9 | 7 | 11 | 11 |
| 4 | 3 | 11 | 11 | 11 |
| 5 | 1 | 11 | 12 | 12 |

**Output:**

```python
12
```

The maximum amount that can be robbed is 12.

## Complexity Analysis

- **Time Complexity:** O(n) – Every house is processed exactly once.
- **Space Complexity:** O(1) – Only two variables are maintained, regardless of the input size.

## Key Learnings

- Understanding Dynamic Programming through decision-making.
- Identifying overlapping subproblems.
- Understanding the choice between robbing and skipping a house.
- Deriving recurrence relations.
- Using previously calculated results to avoid repeated computations.
- Implementing Bottom-Up Dynamic Programming.
- Optimizing space complexity from O(n) to O(1).
- Understanding state transitions using two variables.

## Next Improvement

Explore House Robber II, where the houses are arranged in a circle and the first and last houses are considered adjacent.
