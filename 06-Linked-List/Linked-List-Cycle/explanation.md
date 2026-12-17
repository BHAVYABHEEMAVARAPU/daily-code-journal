# Linked List Cycle – LeetCode 141

## Approach: Hash Set

### Explanation
- Initialize a pointer `curr` at the head of the linked list.
- Create an empty set to store visited nodes.
- Traverse the linked list using the current pointer.
- If the current node is already present in the set, a cycle exists.
- Otherwise, add the current node to the set and move to the next node.
- If the pointer reaches None, the linked list does not contain a cycle.
- Return True if a repeated node is found; otherwise, return False.

### Complexity Analysis
- Time Complexity: O(n) – Each node is visited at most once.
- Auxiliary Space Complexity: O(n) – The set stores visited nodes.

### Key Concepts
- Singly Linked List
- Hash Set
- Cycle Detection
- Node Traversal
