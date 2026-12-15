# Next Greater Element – GeeksforGeeks

## Problem

Given an array, find the next greater element for every element.

The next greater element is the first element to the right
that is strictly greater than the current element.

If no greater element exists, return -1.

## Approach: Brute Force (Nested Loops)

1. Create an empty result list.
2. Traverse the array using the outer loop.
3. For each element, start another loop from the next index.
4. Compare the current element with the elements to its right.
5. If a greater element is found:
   - Append it to the result.
   - Set the found flag to True.
   - Break the inner loop.
6. If no greater element is found, append -1.
7. Return the result list.

## Example

Input:
[4, 5, 2, 10, 8]

Output:
[5, 10, 10, -1, -1]

## Complexity Analysis

- Time Complexity: O(n²) – Nested loops may examine
  multiple elements for every array position.
- Auxiliary Space Complexity: O(1) excluding the output list.
- Output Space Complexity: O(n).

## Key Learnings

- Understanding the Next Greater Element problem.
- Traversing arrays using nested loops.
- Comparing elements with their subsequent elements.
- Finding the first greater element to the right.
- Using a Boolean flag to track whether an element is found.
- Using break to stop unnecessary comparisons.
- Handling cases where no greater element exists.
- Returning -1 when no next greater element is available.

## Optimization

A Monotonic Stack can solve this problem in O(n) time.

## Pattern

Arrays – Next Greater Element – Brute Force
