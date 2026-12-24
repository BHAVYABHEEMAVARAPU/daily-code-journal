# Bulb Switcher

**LeetCode:** 319  
**Difficulty:** Medium  
**Topic:** Mathematics  
**Approach:** Mathematical Pattern / Square Root

## Problem Statement

There are `n` bulbs that are initially off. In the first round, all bulbs are turned on. In each subsequent round, every bulb whose position is divisible by the round number is toggled.

Return the number of bulbs that remain on after all rounds.

## Approach

Instead of simulating every round, use a mathematical observation.

- Each bulb is toggled once for every divisor of its position.
- Divisors usually occur in pairs.
- Therefore, most bulbs are toggled an even number of times and remain off.
- Perfect squares have an odd number of divisors because their square root is counted only once.
- Hence, only bulbs at perfect-square positions remain on.

The answer is:

```python
int(n ** 0.5)
```

## Code

```python
class Solution:
    def bulbSwitch(self, n: int) -> int:
        return int(n ** 0.5)
```

## Code Explanation

- `n ** 0.5`: Calculates the square root of `n`.
- `int()`: Converts the result to an integer, effectively taking the floor for non-negative values.
- `return`: Returns the number of perfect squares from `1` to `n`.

## Example 1

**Input:**
```python
n = 3
```

Perfect squares: `1`

**Output:**
```python
1
```

## Example 2

**Input:**
```python
n = 10
```

Perfect squares:

```python
1, 4, 9
```

**Output:**
```python
3
```

## Dry Run

For `n = 10`:

| Perfect Square | Bulb Position |
|---|---:|
| 1² | 1 |
| 2² | 4 |
| 3² | 9 |

There are three perfect squares less than or equal to 10.

Therefore:

```python
int(10 ** 0.5) = 3
```

## Complexity Analysis

- **Time Complexity:** O(1) – Only one square-root calculation is performed.
- **Space Complexity:** O(1) – No additional data structures are used.

## Key Learnings

- Recognizing mathematical patterns.
- Understanding factors and divisors.
- Learning why perfect squares have an odd number of divisors.
- Replacing simulation with a mathematical formula.
- Using square roots to optimize a problem.
