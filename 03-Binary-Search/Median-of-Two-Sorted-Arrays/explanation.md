# Median of Two Sorted Arrays

**LeetCode Problem:** 4

**Difficulty:** Hard

**Topic:** Arrays, Sorting, Binary Search

## Problem Description

Given two sorted arrays `nums1` and `nums2`, return the median of the two sorted arrays.

The median is:
- The middle element when the total number of elements is odd.
- The average of the two middle elements when the total number of elements is even.

## Approach: Concatenation and Sorting

I solved this problem using Python's list concatenation and built-in sorting function.

### Step 1: Combine Both Arrays

```python
nums = nums1 + nums2
```

The `+` operator combines the elements of both arrays into a single list.

### Step 2: Sort the Combined Array

```python
nums = sorted(nums1 + nums2)
```

The `sorted()` function arranges all elements in ascending order.

### Step 3: Calculate the Median

First, calculate the total number of elements:

```python
n = len(nums)
```

**Case 1: Even number of elements**

If `n % 2 == 0`, the median is the average of the two middle elements.

```python
(nums[n//2 - 1] + nums[n//2]) / 2.0
```

**Case 2: Odd number of elements**

If the total number of elements is odd, return the middle element.

```python
nums[n//2]
```

## Example 1

**Input:**

```python
nums1 = [1, 3]
nums2 = [2]
```

Combined and sorted array:

```python
[1, 2, 3]
```

Total elements = 3 (odd).

Median = 2.

**Output:** `2`

## Example 2

**Input:**

```python
nums1 = [1, 2]
nums2 = [3, 4]
```

Combined and sorted array:

```python
[1, 2, 3, 4]
```

Total elements = 4 (even).

Median:

```python
(2 + 3) / 2 = 2.5
```

**Output:** `2.5`

## Complexity Analysis

Let:
- `m` = length of `nums1`
- `n` = length of `nums2`

| Complexity | Analysis |
|---|---|
| Time | O((m+n) log(m+n)) |
| Auxiliary Space | O(m+n) |

The combined array contains `m+n` elements, and sorting takes O((m+n) log(m+n)) time.

## Key Learnings

- Combining two lists using the `+` operator.
- Using `sorted()` to arrange elements in ascending order.
- Understanding odd and even array lengths.
- Using integer division `//` to access middle indices.
- Calculating the median for both odd and even-sized arrays.
- Understanding the difference between a straightforward sorting approach and an optimized binary search approach.

## Optimization – Future Learning

The problem requires an overall time complexity of O(log(m+n)).

My current approach uses sorting, which is not optimal for the problem's intended complexity.

**Next step:** Learn binary search on partitions to find the median without sorting or constructing a combined array.

## Status

Initial Approach Completed – Sorting and Concatenation.
