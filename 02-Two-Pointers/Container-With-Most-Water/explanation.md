# Container With Most Water

## Problem

Given an integer array `heights`, where each element represents the height of a vertical line, find two lines that, together with the x-axis, form a container that holds the maximum amount of water.

## Approach: Two Pointers

I solved this problem using the Two Pointers technique.

### 1. Initialize two pointers

- `l = 0`: Starts at the first index.
- `r = n - 1`: Starts at the last index.
- `max_area = 0`: Stores the maximum area found so far.

### 2. Calculate the area

The width of the container is the distance between the two pointers:

`width = r - l`

The water height is determined by the shorter line:

`curr_height = min(heights[l], heights[r])`

Therefore:

`area = width * curr_height`

Update the maximum area:

`max_area = max(max_area, width * curr_height)`

### 3. Move the pointers

- If the left height is smaller, move the left pointer forward.
- Otherwise, move the right pointer backward.

**Why?**

The shorter line limits the amount of water the container can hold. Moving the taller line inward would reduce the width without increasing the limiting height. Therefore, we move the shorter line in search of a taller boundary.

### 4. Stop condition

Continue while `l < r`. When the pointers meet, return `max_area`.

## Example

Input:

`heights = [1, 8, 6, 2, 5, 4, 8, 3, 7]`

Output:

`49`

The maximum area is obtained using heights `8` and `7`.

- Width = 8 - 1 = 7
- Height = min(8, 7) = 7
- Area = 7 × 7 = 49

## Complexity Analysis

- **Time Complexity:** O(n) – Each pointer moves through the array at most once.
- **Auxiliary Space Complexity:** O(1) – Only a constant number of variables are used.

## Key Learnings

- Applying the Two Pointers technique to array problems.
- Calculating area using width and minimum height.
- Understanding why the shorter boundary determines the water level.
- Learning when and why to move the left or right pointer.
- Maintaining a maximum value using `max()`.
- Optimizing a brute-force pair-checking approach from O(n²) to O(n).

## Status

Completed – Two Pointers approach.
