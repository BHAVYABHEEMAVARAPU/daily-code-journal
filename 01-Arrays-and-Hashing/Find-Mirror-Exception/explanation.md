
# Find Mirror Exception

## Approach: Set and Digit Reversal

1. Convert the array into a set for efficient lookups.
2. Traverse each number in the array.
3. Reverse its digits using modulo and integer division.
4. Check whether the reversed number exists in the set.
5. Return the original number if its reverse is absent.
6. Return -1 if no such number exists.

## Complexity Analysis

- Time Complexity: O(n × d), where d is the number of digits.
- Space Complexity: O(n) for the set.

## Key Learnings

- Using sets for efficient membership checking.
- Reversing numbers using modulo and integer division.
- Understanding digit manipulation.
- Combining hashing with mathematical operations.
