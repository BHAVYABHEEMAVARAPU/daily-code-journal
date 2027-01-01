# Linked List Cycle II – LeetCode 142

## Problem Statement

Given the head of a linked list, return the node where the cycle begins.

A cycle exists when a node's `next` pointer points to a previously visited node, creating a loop in the linked list.

If there is no cycle, return `None`.

## Approach: Hash Set

We use a **Hash Set** to store the nodes we have already visited.

Whenever we visit a node, we check whether it is already present in the set.

- If the node is already present, it means we have found the starting point of the cycle.
- If it is not present, add it to the set and move to the next node.
- If we reach `None`, there is no cycle, so return `None`.

## Steps

1. Initialize `curr` with the head of the linked list.
2. Create an empty set called `visited`.
3. Traverse the linked list using a while loop.
4. Check whether the current node is already present in `visited`.
5. If yes, return the current node.
6. Otherwise, add the current node to the set.
7. Move to the next node using `curr = curr.next`.
8. If the traversal reaches `None`, return `None`.

## Python Code

```python
class Solution:
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        curr=head
        visited=set()
        while curr:
            if curr in visited:
                return curr
            visited.add(curr)
            curr=curr.next
        return None
```

## Code Explanation

- `curr = head` – Starts traversal from the first node.
- `visited = set()` – Creates an empty set to store visited nodes.
- `while curr:` – Continues traversing until the current node becomes `None`.
- `if curr in visited:` – Checks whether the current node has already been visited.
- `return curr` – Returns the node if it is already present in the set. This is the starting node of the cycle.
- `visited.add(curr)` – Stores the current node in the set.
- `curr = curr.next` – Moves to the next node.
- `return None` – Returns `None` if no cycle is found.

## Dry Run

Consider the following linked list:

```text
3 → 2 → 0 → -4
    ↑         |
    |_________|
```

The last node points back to the node containing `2`.

**Step 1:**

Current node = 3

- Node 3 is not in the set.
- Add 3.

```python
visited = {3}
```

**Step 2:**

Current node = 2

- Node 2 is not in the set.
- Add 2.

```python
visited = {3, 2}
```

**Step 3:**

Current node = 0

- Node 0 is not in the set.
- Add 0.

```python
visited = {3, 2, 0}
```

**Step 4:**

Current node = -4

- Node -4 is not in the set.
- Add -4.

```python
visited = {3, 2, 0, -4}
```

**Step 5:**

The next node is 2.

- Node 2 is already present in the set.
- Therefore, return node 2.

**Output:** The node containing value `2`.

## Complexity Analysis

**Time Complexity: O(n)**

- We traverse the linked list only once.
- Each node is visited at most once before the cycle is detected.
- Set lookup and insertion take O(1) average time.

**Space Complexity: O(n)**

- The set stores the visited nodes.
- In the worst case, it may contain all n nodes.

## Alternative Approach: Floyd's Cycle Detection Algorithm

We can also solve this problem using the Slow and Fast Pointer technique.

1. Initialize two pointers, `slow` and `fast`, at the head.
2. Move `slow` one step at a time.
3. Move `fast` two steps at a time.
4. If they meet, a cycle exists.
5. Reset `slow` to the head.
6. Move both pointers one step at a time.
7. The node where they meet again is the starting point of the cycle.

**Complexity:**
- Time Complexity: O(n)
- Space Complexity: O(1)

## Key Takeaway

A Hash Set helps identify previously visited nodes in a linked list.

If a node is encountered again, it means a cycle exists, and that repeated node is the starting point of the cycle.

The Hash Set approach is easy to understand, while Floyd's Cycle Detection Algorithm provides an optimized solution with constant extra space.
