# Merge Two Sorted Lists – LeetCode 21

## Approach: Dummy Node + Two Pointers

### Explanation

- Create a dummy node to simplify the construction of the merged linked list.
- Initialize a current pointer at the dummy node.
- Compare the values of the two linked lists.
- Attach the node with the smaller value to the merged list.
- Move the pointer of the list from which the node was selected.
- Continue until one of the lists becomes empty.
- Attach the remaining nodes directly to the merged list.
- Return `dummy.next` as the head of the merged linked list.

### Complexity Analysis

- **Time Complexity:** O(n + m) – Each node from both lists is visited at most once.
- **Auxiliary Space Complexity:** O(1) – Only a constant number of pointers are used.

### Key Concepts

- Singly Linked List
- Dummy Node
- Two Pointers
- Sorted List Merging
- Pointer Manipulation
- Linked List Traversal
