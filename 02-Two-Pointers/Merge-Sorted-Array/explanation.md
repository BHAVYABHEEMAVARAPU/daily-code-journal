# Merge Sorted Array

**Topic:** Two Pointers / Arrays  
**Difficulty:** Easy

## Problem Understanding

We are given two sorted arrays, `nums1` and `nums2`.

- `nums1` has enough extra space at the end to hold all elements of `nums2`.
- `m` represents the number of valid elements in `nums1`.
- `n` represents the number of elements in `nums2`.

The goal is to merge both arrays into `nums1` in sorted order, modifying `nums1` in place.

## My First Approach: Nested Loops

I initially tried using nested loops to find positions containing zero in `nums1` and replace them with elements from `nums2`.

### What I learned

- Nested loops can make the logic unnecessarily complicated.
- Zero cannot safely be treated as an empty-space marker because zero can also be a valid array element.
- The approach does not correctly compare the elements of both sorted arrays.
- Python's `list.sort()` modifies the list in place and returns `None`.

## My Second Approach: Slice Assignment and Sorting

```python
nums1[m:] = nums2
nums1.sort()
```

### How it works

1. `nums1[m:] = nums2` replaces the unused portion of `nums1` with the elements of `nums2`.
2. `nums1.sort()` sorts the combined array in place.

This approach works for the problem because both arrays' values are combined before sorting.

### Complexity Analysis

Let `m` and `n` be the lengths of the valid portions of the two arrays.

- **Time Complexity:** O((m+n) log(m+n)) for sorting.
- **Auxiliary Space:** Depends on Python's sorting implementation.

## Further Optimization

The intended optimal approach is to use three pointers and merge from the end of `nums1`.

This avoids sorting the combined array and achieves:

- **Time Complexity:** O(m+n)
- **Auxiliary Space:** O(1) auxiliary space

I will practise this optimized approach next.

## Key Takeaways

- Slice assignment can replace a portion of a list.
- `sort()` modifies a list in place.
- Zero should not automatically be treated as an empty placeholder.
- Understanding a working solution is a step toward finding an optimal solution.
