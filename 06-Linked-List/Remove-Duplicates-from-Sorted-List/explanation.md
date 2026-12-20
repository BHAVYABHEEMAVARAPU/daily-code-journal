# Remove Duplicates from Sorted List – LeetCode 83

## Approach: In-Place Deletion

### Explanation

- Initialize a current pointer at the head of the linked list.
- Traverse the list while the current node and its next node exist.
- Compare the values of the current node and the next node.
- If both values are equal, skip the next node using `curr.next = curr.next.next`.
- Otherwise, move the current pointer to the next node.
- Continue until the end of the linked list.
- Return the original head.

Since the linked list is sorted, duplicate values are always adjacent.

### Complexity Analysis

- **Time Complexity:** O(n) – Each node is visited at most once.
- **Auxiliary Space Complexity:** O(1) – Only a constant number of pointers are used.

### Key Concepts

- Singly Linked List
- Duplicate Removal
- Pointer Manipulation
- In-Place Deletion
- Sorted Linked List
- Linked List Traversal
