# Best Time to Buy and Sell Stock

## Problem Description

Given an array of prices where `prices[i]` represents the stock price on the ith day, find the maximum profit that can be achieved by buying on one day and selling on a later day.

If no profit is possible, return 0.

## Approach: Two Pointers

I solved this problem using two pointers to track the buying and selling days.

### Steps

1. Initialize two pointers:
   - `l = 0` represents the buying day.
   - `r = 1` represents the selling day.
2. Initialize `max_prof = 0`.
3. Traverse the array while the selling pointer is within its bounds.
4. If the buying price is less than or equal to the selling price:
   - Calculate the current profit.
   - Update the maximum profit.
5. Otherwise, move the buying pointer to the current selling pointer because a lower buying price has been found.
6. Move the selling pointer forward.
7. Return the maximum profit.

## Python Solution

```python
class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        l, r = 0, 1
        max_prof = 0

        while r < len(prices):
            if prices[l] <= prices[r]:
                curr_prof = prices[r] - prices[l]
                max_prof = max(max_prof, curr_prof)
            else:
                l = r
            r += 1

        return max_prof
```

## Example

**Input:**
```python
prices = [7, 1, 5, 3, 6, 4]
```

**Output:**
```python
5
```

**Explanation:**

Buy the stock at price 1 and sell it later at price 6.

Maximum profit = 6 - 1 = 5.

## Complexity Analysis

- **Time Complexity:** O(n) – The selling pointer traverses the array once.
- **Auxiliary Space Complexity:** O(1) – Only a constant number of variables are used.

## What I Learned

- Applying the two-pointer technique to stock prices.
- Tracking buying and selling positions.
- Updating the buying pointer when a lower price is found.
- Calculating and maintaining maximum profit.
- Solving an array problem in linear time without additional data structures.

This is my independently implemented two-pointer approach.
