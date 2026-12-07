# Reverse Linked List

- **Platform:** LeetCode
- **Problem Number:** 206
- **Difficulty:** Easy
- **Topic:** Linked List
- **Approach:** Iterative – Three Pointers

## Problem Statement

Given the head of a singly linked list, reverse the list and return the reversed list.

## Example

**Input:**
`1 -> 2 -> 3 -> 4 -> 5 -> None`

**Output:**
`5 -> 4 -> 3 -> 2 -> 1 -> None`

## Approach

Use three pointers: `prev`, `curr`, and `next`.

1. Initialize `curr` with the head of the linked list.
2. Initialize `prev` as `None`.
3. Traverse the linked list using a while loop.
4. Store the next node in a temporary variable before changing the link.
5. Reverse the current node's link by pointing it to `prev`.
6. Move `prev` and `curr` one step forward.
7. Continue until all nodes are reversed.
8. Return `prev` as the new head.

## Code

```python
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        curr = head
        prev = None

        while curr:
            next = curr.next
            curr.next = prev
            prev = curr
            curr = next

        return prev
