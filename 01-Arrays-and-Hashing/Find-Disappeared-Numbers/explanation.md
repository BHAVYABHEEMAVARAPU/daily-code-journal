
# Find All Numbers Disappeared in an Array

## Approach: Brute Force

The array contains numbers in the range 1 to n. The goal is to find the numbers in this range that are missing from the array.

### How it works
1. Create an empty list to store missing numbers.
2. Start checking from 1.
3. Continue until reaching the length of the array.
4. Check whether the current number exists in the array.
5. If it does not exist, append it to the result.
6. Return the result.

### Complexity Analysis
- Time Complexity: O(n²) – List membership checking takes O(n) and is performed for up to n numbers.
- Auxiliary Space Complexity: O(k) – Where k is the number of missing numbers stored in the result.

### Optimization Opportunity
A set can provide faster membership checks, reducing the expected time complexity to O(n), with O(n) additional space.
