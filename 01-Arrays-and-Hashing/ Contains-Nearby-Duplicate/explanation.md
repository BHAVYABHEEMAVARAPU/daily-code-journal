
# Contains Nearby Duplicate

- **LeetCode:** 219
- **Difficulty:** Easy
- **Topic:** Arrays & Hashing
- **Approach:** Hash Map / Last Seen Index

## Approach

1. Create a dictionary called `seen` to store numbers and their most recent indices.
2. Traverse the array using `enumerate()`.
3. Check whether the current number already exists in the dictionary.
4. If it exists, calculate the difference between the current index and its previous index.
5. If the difference is less than or equal to k, return True.
6. Otherwise, update the dictionary with the current index.
7. If no nearby duplicate is found, return False.

## Example

Input:
nums = [1, 2, 3, 1]
k = 3

Output:
True

Explanation:
The number 1 appears at indices 0 and 3.
The index difference is 3, which is <= k.

## Complexity Analysis

- **Time Complexity:** O(n)
- **Space Complexity:** O(n)

## Key Learning

Practised hash maps, dictionary lookups, enumerate(), and tracking the most recent index of an element.
