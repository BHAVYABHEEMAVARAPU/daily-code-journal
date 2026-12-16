# Middle of the Linked List – LeetCode 876

## Approach: Slow and Fast Pointers

### Explanation
- Initialize two pointers, slow and fast, at the head.
- Move slow one step at a time.
- Move fast two steps at a time.
- When fast reaches the end, slow points to the middle node.
- Return slow.

For an even-length linked list, the algorithm returns the second middle node.

### Complexity Analysis
- Time Complexity: O(n) – The fast pointer traverses the linked list at twice the speed.
- Auxiliary Space Complexity: O(1) – Only two pointers are used.

### Key Concepts
- Singly Linked List
- Two Pointer Technique
- Slow and Fast Pointers
- Tortoise and Hare Algorithm
