# DSA Progress Tracker – November 2026

## Daily Progress

| Day | Problem | Topic | Difficulty | Status |
|---|---|---|---|---|
| Day 1 | Contains Duplicate | Arrays & Hashing | Easy | Completed |
| Day 1 | Valid Anagram | Arrays & Hashing | Easy | Completed |
| Day 2 | Two Sum | Arrays & Hashing | Easy | Completed |
| Day 2 | Group Anagrams | Arrays & Hashing | Medium | Completed |
| Day 2 | Top K Frequent Elements | Arrays & Hashing | Medium | Completed |
| Day 3 | Product of Array Except Self | Arrays & Hashing | Medium | Initial Approach Completed |
| Day 4 | Longest Consecutive Sequence | Arrays & Hashing | Medium | Completed |
| Day 5 | Encode and Decode Strings | Arrays & Hashing | Medium | Completed |
| Day 6 | Valid Palindrome | Two Pointers | Easy | Completed |
| Day 6 | Reverse Integer | Math & Geometry | Medium | Completed |
| Day 6 | Missing Number | Arrays & Hashing | Easy | Completed |
| Day 6 | Find X in Sorted Array | Searching | Easy | Completed |
| Day 7 | Merge Sorted Array | Two Pointers | Easy | Working Approach Completed |
| Day 7 | Two Sum II – Input Array Is Sorted | Two Pointers | Medium | Completed |
| Day 8 | Count Dominant Elements | Arrays | Easy | Completed – Contest |
| Day 8 | Container With Most Water | Two Pointers | Medium | Completed |
| Day 9 | Median of Two Sorted Arrays | Arrays & Sorting | Hard | Initial Approach Completed – Sorting |
| Day 10 | Search Insert Position | Binary Search | Easy | Initial Approach Completed – Linear Search |
| Day 10 | First and Last Occurrence | Binary Search / Arrays | Medium | Initial Approach Completed – Two Pointers |
| Day 10 | Search in Rotated Sorted Array I | Binary Search / Arrays | Medium | Initial Approach Completed – Linear Search |
| Day 10 | Binary Search | Binary Search | Easy | Completed – Iterative Approach |

## Updated Statistics

- **Total Problems Practised:** 21
- **Easy:** 10
- **Medium:** 10
- **Hard:** 1

**Topics Covered:** Arrays & Hashing, Two Pointers, Math & Geometry, Searching, Arrays, Sorting, Binary Search.

## Key Learnings

### Day 1
- Using sets to identify duplicates.
- Using dictionaries to count character frequencies.
- Comparing frequency dictionaries to validate anagrams.

### Day 2
- Solving Two Sum using nested loops.
- Understanding array indices and pair comparisons.
- Avoiding duplicate pair checks using `j = i + 1`.
- Brute-force time complexity: O(n²).
- Auxiliary space complexity: O(1).
- Using `sorted()` and `join()` to generate common keys for anagrams.
- Using dictionaries to group anagrams.
- Creating nested lists dynamically.
- Understanding `dict.values()` to retrieve grouped results.
- Sorting-based Group Anagrams time complexity: O(n × k log k).
- Using dictionaries for frequency counting.
- Sorting dictionary keys based on their values.
- Understanding `key=freq.get` and `reverse=True`.
- Using list slicing to retrieve the top K elements.
- Top K Frequent Elements time complexity: O(n + m log m).

### Day 3 – Product of Array Except Self
- Using `math.prod()` to calculate the product of array elements.
- Using `count()` to identify the number of zeros.
- Handling arrays with no zeros, exactly one zero, and multiple zeros.
- Using generator expressions to calculate the product of non-zero elements.
- Understanding how zero affects multiplication.
- Implementing conditional logic for different edge cases.
- Learning that the original problem prohibits division.
- Next step: Solve using prefix and suffix products.

### Day 4 – Longest Consecutive Sequence
- Using sets to remove duplicate elements.
- Understanding average O(1) membership checking.
- Identifying the starting point of a consecutive sequence using `num - 1 not in l`.
- Traversing consecutive numbers using a `while` loop.
- Counting the length of consecutive sequences.
- Using `max()` to maintain the longest sequence.
- Avoiding unnecessary repeated traversal.
- Achieving O(n) average time complexity using a set.

### Day 5 – Encode and Decode Strings
- Designing a custom string encoding format.
- Using length-prefix encoding to preserve string boundaries.
- Using `len()` and string concatenation.
- Understanding delimiters and their role in encoding.
- Using two pointers to traverse an encoded string.
- Finding delimiters using a `while` loop.
- Extracting substrings using string slicing.
- Converting string representations of numbers using `int()`.
- Reconstructing the original list of strings.
- Handling words containing delimiter characters using length information.

### Day 6
- Cleaning strings using `isalnum()` and `lower()`.
- Using `"".join()` with generator expressions.
- Reversing strings using slicing `[::-1]`.
- Checking palindromes through string comparison.
- Extracting digits using the modulo operator `%`.
- Removing digits using integer division `//`.
- Reversing integers mathematically.
- Handling negative numbers using `abs()` and sign restoration.
- Understanding signed 32-bit integer limits and overflow handling.
- Using mathematical formulas to find missing numbers.
- Calculating expected and actual array sums.
- Finding missing values using the difference between two sums.
- Implementing linear search using array indices.
- Returning the index of a matching element.
- Returning `-1` when the target is not found.
- Understanding the difference between linear search O(n) and binary search O(log n).
- Recognizing how sorted arrays can help optimize searching.

### Day 7 – Merge Sorted Array & Two Sum II
- Using nested loops to attempt array merging.
- Understanding why zero cannot always be treated as an empty placeholder.
- Using slice assignment to insert elements into an array.
- Understanding in-place sorting using `sort()`.
- Recognizing the difference between a working approach and an optimal approach.
- Using two pointers to solve problems involving sorted arrays.
- Moving the left pointer when the current sum is smaller than the target.
- Moving the right pointer when the current sum is greater than the target.
- Understanding 1-based indexing in Two Sum II.
- Achieving O(n) time and O(1) auxiliary space using two pointers in Two Sum II.
- Next step: Implement the optimal three-pointer approach for Merge Sorted Array.

### Day 8 – Contest & Two Pointers
- Participating in a LeetCode Weekly Contest.
- Understanding the concept of dominant elements based on the average of immediate neighbors.
- Handling boundary elements that have only one immediate neighbor.
- Recognizing that a single element with no neighbors is considered dominant.
- Applying two pointers to solve Container With Most Water.
- Calculating container width using `r - l`.
- Using the minimum of two heights to determine the water level.
- Calculating area using `width × height`.
- Updating the maximum area using `max()`.
- Understanding why the pointer at the shorter line should move.
- Reducing the brute-force O(n²) approach to O(n) time.
- Achieving O(1) auxiliary space using two pointers.

### Day 9 – Median of Two Sorted Arrays
- Combining two arrays using concatenation.
- Using `sorted()` to arrange the combined elements.
- Understanding how to find the median of an odd-length array.
- Finding the two middle elements in an even-length array.
- Calculating the average of the two middle elements.
- Understanding integer division and floating-point division.
- Recognizing the difference between a correct initial approach and an optimal solution.
- Understanding the sorting-based time complexity: O((m+n) log(m+n)).
- Understanding the auxiliary space complexity: O(m+n).
- Learning that the expected optimal approach uses binary search on partitions.
- Next step: Implement the binary-search solution with O(log(min(m,n))) time complexity.

### Day 10 – Binary Search Practice

**Search Insert Position**
- Using linear search to find an element's position.
- Understanding the condition `nums[i] >= target`.
- Finding the correct insertion index while maintaining sorted order.
- Handling cases where the target is smaller than all elements or greater than all elements.
- Returning `len(nums)` when the target belongs at the end.
- Understanding linear search O(n) versus binary search O(log n).

**First and Last Occurrence**
- Using two pointers to search from both ends of a sorted array.
- Finding the first and last occurrence of a target.
- Moving the left pointer when the current element is smaller than the target.
- Moving the right pointer when the current element is greater than or equal to the target.
- Returning `[-1, -1]` when the target is not found.
- Understanding how two binary searches can optimize the solution.

**Search in Rotated Sorted Array I**
- Implementing linear search in a rotated sorted array.
- Traversing the array using a `for` loop.
- Returning the target's index when found.
- Returning `-1` when the target is absent.
- Understanding that modified binary search can exploit the sorted portions of a rotated array.

**Binary Search**
- Understanding the divide-and-conquer approach.
- Initializing low and high pointers.
- Calculating the middle index using `(l + h) // 2`.
- Comparing the middle element with the target.
- Eliminating half of the search space in every iteration.
- Updating the left and right boundaries based on comparisons.
- Achieving O(log n) time complexity.
- Achieving O(1) auxiliary space using iterative binary search.

## Next Goal

- Continue practising Arrays & Hashing.
- Learn the optimized Two Sum solution using a hash map.
- Explore frequency-counting approaches for Group Anagrams.
- Explore bucket sort for Top K Frequent Elements.
- Solve Product of Array Except Self without division.
- Practice explaining time and space complexity during interviews.
- Learn Binary Search and optimize Find X in Sorted Array.
- Revisit Search Insert Position using binary search.
- Optimize First and Last Occurrence using two binary searches.
- Implement modified binary search for Search in Rotated Sorted Array.
- Implement the three-pointer approach for Merge Sorted Array.
- Practise more Two Pointers problems.
- Solve Trapping Rain Water using an optimized approach.
- Revisit Median of Two Sorted Arrays and implement the binary-search partition approach.
- Continue participating in LeetCode contests to improve problem-solving skills.

---

## Overall Progress

- **Current Progress: 21 / 150 Problems**
- **Completion: 14%**
- **Remaining Problems: 129**

