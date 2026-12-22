# Palindrome Linked List

- **LeetCode:** [234. Palindrome Linked List](https://leetcode.com/problems/palindrome-linked-list/)
- **Difficulty:** Easy
- **Topic:** Linked List
- **Approach:** Array/List-Based Approach

## Problem Statement

Given the head of a singly linked list, determine whether the linked list is a palindrome.

A palindrome is a sequence that reads the same forward and backward.

Return `True` if the linked list is a palindrome; otherwise, return `False`.

## Approach: Array/List-Based Approach

In this approach, we traverse the linked list and store all node values in a Python list. Then, we compare the original list with its reversed version.

### Steps

1. Create an empty Python list `l`.
2. Initialize a pointer `curr` with the head of the linked list.
3. Traverse the linked list until `curr` becomes `None`.
4. Append each node's value to the list.
5. Move the pointer to the next node.
6. Compare the list with its reversed version using `l[::-1]`.
7. If both lists are equal, return `True`; otherwise, return `False`.

### Python Code

```python
class Solution:
    def isPalindrome(self, head: ListNode | None) -> bool:
        l = []
        curr = head

        while curr:
            if curr:
                l.append(curr.val)
            curr = curr.next

        if l == l[::-1]:
            return True

        return False
```

## Code Explanation

- `l = []`: Creates an empty list to store linked list values.
- `curr = head`: Initializes a pointer at the beginning of the linked list.
- `while curr:`: Traverses the linked list until the end is reached.
- `l.append(curr.val)`: Stores the current node's value in the list.
- `curr = curr.next`: Moves the pointer to the next node.
- `l[::-1]`: Creates a reversed copy of the list using Python slicing.
- `l == l[::-1]`: Checks whether the original list and reversed list are identical.
- `return True`: Returns `True` if the linked list is a palindrome.
- `return False`: Returns `False` if the linked list is not a palindrome.

## Example 1

**Input:**

```text
head = [1, 2, 2, 1]
```

**Stored List:**

```text
l = [1, 2, 2, 1]
```

**Reversed List:**

```text
l[::-1] = [1, 2, 2, 1]
```

Since both lists are equal:

**Output:** `True`

## Example 2

**Input:**

```text
head = [1, 2]
```

**Stored List:**

```text
l = [1, 2]
```

**Reversed List:**

```text
l[::-1] = [2, 1]
```

Since both lists are different:

**Output:** `False`

## Why Does This Approach Work?

A palindrome contains the same sequence of values when read from both directions.

By storing all linked list values in a Python list, we can easily compare the original sequence with its reversed sequence.

If both sequences are identical, the linked list is a palindrome.

## Complexity Analysis

| Complexity | Value | Explanation |
|---|---|---|
| Time Complexity | O(n) | Traversing, reversing, and comparing the values take linear time. |
| Space Complexity | O(n) | An additional Python list stores all node values. |

Here, `n` represents the number of nodes in the linked list.

## Key Learnings

- Learned how to check whether a linked list is a palindrome.
- Practised linked list traversal using a pointer.
- Learned to store linked list values in a Python list.
- Used Python slicing `[::-1]` to reverse a list.
- Understood how to compare a sequence with its reverse.
- Learned a simple approach to solve linked list problems using an auxiliary data structure.

## Optimization / Next Steps

The current approach uses O(n) extra space.

An optimized approach can solve this problem using O(1) auxiliary space:

1. Find the middle node using slow and fast pointers.
2. Reverse the second half of the linked list.
3. Compare both halves node by node.
4. Return the result of the comparison.

**Optimized Complexity:**
- Time Complexity: O(n)
- Auxiliary Space Complexity: O(1)

**Important Interview Point:** The current solution is simple and correct, but understanding the slow-and-fast-pointer and in-place reversal approach is important for solving this problem with constant extra space.
