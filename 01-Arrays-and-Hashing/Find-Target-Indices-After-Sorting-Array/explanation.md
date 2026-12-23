# Find Target Indices After Sorting Array

- **LeetCode:** [2089. Find Target Indices After Sorting Array](https://leetcode.com/problems/find-target-indices-after-sorting-array/)
- **Difficulty:** Easy
- **Topic:** Arrays
- **Approach:** Sorting and Linear Search

## Problem Statement

Given an integer array `nums` and an integer `target`, sort the array in non-decreasing order and return a list of all indices where the value equals the target.

## Approach: Sorting and Linear Search

First, sort the given array using Python's `sorted()` function. Then, traverse the sorted array and collect all indices where the element matches the target.

### Steps

1. Create an empty list `l` to store the target indices.
2. Sort the array using `sorted(nums)` and store it in `k`.
3. Traverse the sorted array using a loop.
4. Check whether `k[i] == target`.
5. If the condition is true, append the index `i` to the result list.
6. Return the list containing all matching indices.

## Python Code

```python
class Solution:
    def targetIndices(self, nums: list[int], target: int) -> list[int]:
        l = []
        k = sorted(nums)

        for i in range(len(nums)):
            if k[i] == target:
                l.append(i)

        return l
```

## Code Explanation

- `l = []`: Creates an empty list to store matching indices.
- `k = sorted(nums)`: Sorts the array in ascending order without modifying the original array.
- `for i in range(len(nums))`: Traverses every index of the sorted array.
- `if k[i] == target`: Checks whether the current element equals the target.
- `l.append(i)`: Adds the current index to the result list.
- `return l`: Returns all indices where the target occurs.

## Example

**Input:**

```text
nums = [1, 2, 5, 2, 3]
target = 2
```

**After Sorting:**

```text
[1, 2, 2, 3, 5]
```

**Matching Indices:**

- Index 1 → Value 2
- Index 2 → Value 2

**Output:**

```text
[1, 2]
```

## Dry Run

| Index | Element | Condition | Result |
|---|---:|---|---|
| 0 | 1 | 1 == 2 → False | [] |
| 1 | 2 | 2 == 2 → True | [1] |
| 2 | 2 | 2 == 2 → True | [1, 2] |
| 3 | 3 | 3 == 2 → False | [1, 2] |
| 4 | 5 | 5 == 2 → False | [1, 2] |

**Final Output:** `[1, 2]`

## Complexity Analysis

| Complexity | Value | Explanation |
|---|---|---|
| Time Complexity | O(n log n) | Sorting takes O(n log n), followed by a linear traversal. |
| Auxiliary Space | O(n) | `sorted()` creates a new sorted list. |

## Key Learnings

- Learned how to sort an array using Python's `sorted()` function.
- Practised traversing a sorted array using indices.
- Understood how to find all occurrences of a target element.
- Learned to store matching indices in a result list.
- Improved understanding of sorting and searching techniques.

## Possible Optimization

Instead of sorting and traversing the entire array, binary search can be used to find the first and last positions of the target in the sorted array.

This can reduce the search time after sorting to O(log n).
