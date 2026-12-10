
# Maximum Subarray

- **LeetCode:** 53
- **Difficulty:** Medium
- **Topic:** Arrays / Dynamic Programming
- **Approach:** Kadane's Algorithm

## Approach

1. Initialize `max_sum` with the first element.
2. Traverse the array and add each element to `current_sum`.
3. Update `max_sum` whenever a larger sum is found.
4. If `current_sum` becomes negative, reset it to zero.
5. Return the maximum subarray sum.

## Example

Input:
[-2,1,-3,4,-1,2,1,-5,4]

Output:
6

Maximum subarray:
[4,-1,2,1]

## Complexity Analysis

- **Time Complexity:** O(n)
- **Space Complexity:** O(1)

## Key Learning

Learned Kadane's Algorithm and how resetting a negative running sum helps identify the maximum-sum contiguous subarray.
