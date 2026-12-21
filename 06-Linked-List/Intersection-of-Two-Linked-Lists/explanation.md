# Intersection of Two Linked Lists

- **LeetCode:** [160. Intersection of Two Linked Lists](https://leetcode.com/problems/intersection-of-two-linked-lists/)
- **Difficulty:** Easy
- **Topic:** Linked List
- **Approach:** Two-Pointer Switching Technique

## Problem Statement

Given the heads of two singly linked lists, `headA` and `headB`, find the node at which the two linked lists intersect.

If the two linked lists do not intersect, return `None`.

**Important:** The intersection is based on node references, not node values. Two nodes containing the same value are not necessarily the same node.

## Approach: Two-Pointer Switching

The two-pointer switching technique helps find the intersection without calculating the lengths of the linked lists.

### Steps

1. Initialize two pointers, `curr1` and `curr2`, at the heads of the two linked lists.
2. Traverse both linked lists simultaneously.
3. When `curr1` reaches the end of List A (`None`), redirect it to `headB`.
4. When `curr2` reaches the end of List B (`None`), redirect it to `headA`.
5. Continue until both pointers point to the same node.
6. Return either pointer.

### Python Code

```python
class Solution:
    def getIntersectionNode(self, headA, headB):
        curr1 = headA
        curr2 = headB

        while curr1 != curr2:
            curr1 = curr1.next if curr1 else headB
            curr2 = curr2.next if curr2 else headA

        return curr1
```

## Code Explanation

- `curr1 = headA`: Initializes the first pointer at the beginning of List A.
- `curr2 = headB`: Initializes the second pointer at the beginning of List B.
- `while curr1 != curr2`: Continues traversal until both pointers refer to the same node.
- `curr1 = curr1.next if curr1 else headB`: Moves the first pointer forward. If it reaches the end, it switches to the head of List B.
- `curr2 = curr2.next if curr2 else headA`: Moves the second pointer forward. If it reaches the end, it switches to the head of List A.
- `return curr1`: Returns the intersection node or `None` if no intersection exists.

## Example

**List A:** 4 → 1 → 8 → 4 → 5

**List B:** 5 → 6 → 1 → 8 → 4 → 5

The two lists intersect at the node with value `8`.

Both pointers traverse the two lists. After switching their starting heads, they cover equal total distances and eventually meet at the intersection node.

**Output:** Node with value `8`.

## Why Does This Approach Work?

Let:
- `a` = length of List A before the intersection.
- `b` = length of List B before the intersection.
- `c` = length of the common intersecting portion.

The first pointer travels `a + c + b` nodes, while the second pointer travels `b + c + a` nodes.

Both travel the same total distance. Therefore, they meet at the intersection node.

If there is no intersection, both pointers eventually reach `None` simultaneously.

## Complexity Analysis

| Complexity | Value | Explanation |
|---|---|---|
| Time | O(m + n) | Each pointer traverses both lists at most once. |
| Auxiliary Space | O(1) | Only two pointers are used. |

Here, `m` and `n` represent the lengths of the two linked lists.

## Key Learning

- Learned how to find the intersection of two linked lists using two pointers.
- Understood the pointer-switching technique.
- Learned how switching heads eliminates the difference in linked list lengths.
- Understood the difference between comparing node values and node references.
- Solved the problem without calculating linked list lengths or using extra data structures.
- Improved understanding of linked list traversal and pointer manipulation.

**Important Interview Point:** Always compare nodes using `curr1 != curr2`, not `curr1.val != curr2.val`, because the problem asks for the same node reference, not just an equal value.
