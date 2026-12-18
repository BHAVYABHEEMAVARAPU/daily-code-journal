# Remove Linked List Elements – LeetCode 203

## Approach: Dummy Node

### Explanation

- Create a dummy node pointing to the original head.
- Initialize a current pointer at the dummy node.
- Traverse the linked list while the next node exists.
- If the next node's value matches the target value, skip it by updating `curr.next`.
- Otherwise, move the current pointer to the next node.
- Return `dummy.next` as the new head.

The dummy node helps handle cases where the original head itself needs to be deleted.

### Complexity Analysis

- **Time Complexity:** O(n) – Each node is visited at most once.
- **Auxiliary Space Complexity:** O(1) – Only a constant number of pointers are used.

### Key Concepts

- Singly Linked List
- Dummy Node
- Pointer Manipulation
- Node Deletion
- Linked List Traversal
