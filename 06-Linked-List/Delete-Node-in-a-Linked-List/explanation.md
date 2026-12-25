# Delete Node in a Linked List

**LeetCode:** 237  
**Difficulty:** Easy  
**Topic:** Linked List  
**Approach:** Node Value Replacement and Pointer Update

## Problem Statement

You are given a node from a singly linked list. Delete that node from the linked list.

You are not given access to the head of the linked list. You are given only the node that needs to be deleted.

**Note:** The given node is guaranteed not to be the tail node.

## Approach

Since we do not have access to the previous node, we cannot directly change its `next` pointer.

Instead:
1. Copy the value of the next node into the current node.
2. Update the current node's `next` pointer to skip the next node.
3. This effectively removes the given node's original value from the linked list.

## Code

```python
class Solution:
    def deleteNode(self, node: ListNode) -> None:
        node.val = node.next.val
        node.next = node.next.next
```

## Code Explanation

- `node.val = node.next.val`: Copies the next node's value into the current node.
- `node.next = node.next.next`: Updates the pointer to skip the next node, effectively removing it from the linked list.

**Note:** `pass` is unnecessary because the function already performs the required operations.

## Example

**Input:**

```text
Linked List: 4 → 5 → 1 → 9
Node to delete: 5
```

**Step 1:** Copy the next node's value into the given node.

```text
4 → 1 → 1 → 9
```

**Step 2:** Skip the next node by updating the pointer.

```text
4 → 1 → 9
```

**Output:**

```text
4 → 1 → 9
```

## Complexity Analysis

- **Time Complexity:** O(1) – Only two constant-time operations are performed.
- **Space Complexity:** O(1) – No additional memory is required.

## Key Learnings

- Understanding node deletion in singly linked lists.
- Deleting a node without accessing the head or previous node.
- Using value replacement.
- Updating pointers to skip nodes.
- Performing in-place linked list modifications.
- Understanding constant-time linked list operations.

## Important Observation

Normally, deleting a node requires access to its previous node so that its `next` pointer can be updated.

In this problem, the previous node is unavailable. Therefore, we copy the next node's value into the current node and skip the next node.

**Limitation:** This technique works only because the given node is guaranteed not to be the last node in the linked list.
