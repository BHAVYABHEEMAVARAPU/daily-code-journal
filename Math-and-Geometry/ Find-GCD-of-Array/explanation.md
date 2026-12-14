# Find Greatest Common Divisor of Array – LeetCode 1979

## Approach: Brute Force

1. Find the minimum element in the array.
2. Find the maximum element in the array.
3. Start checking divisors from the minimum element.
4. Check whether the current number divides both minimum and maximum.
5. Return the first common divisor found.

## Complexity Analysis

- Time Complexity: O(min(nums))
- Auxiliary Space Complexity: O(1)

## Key Learnings

- Finding minimum and maximum array elements.
- Understanding divisibility.
- Finding common divisors.
- Using modulo (%) to check divisibility.
- Traversing numbers in descending order.
- Understanding the Greatest Common Divisor (GCD).

## Optimization

Python's math.gcd() function can calculate the GCD efficiently.
