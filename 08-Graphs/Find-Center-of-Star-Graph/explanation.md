# Find Center of Star Graph – LeetCode 1791

## Problem Statement

You are given an undirected star graph consisting of `n` nodes numbered from `1` to `n`.

A star graph has one central node connected to all other nodes.

You are given an array `edges`, where each pair `[u, v]` represents an edge between nodes `u` and `v`.

Return the center node of the star graph.

## Approach: Hash Set

We use a **Hash Set** to identify the central node.

In a star graph, the center node appears in every edge. Therefore, when we encounter a node that is already present in the set, it must be the center node.

### Steps

1. Create an empty set called `seen`.
2. Traverse each edge `(u, v)` in the array.
3. Check whether `u` is already present in the set.
4. If yes, return `u` because it is the center node.
5. Otherwise, check whether `v` is already present.
6. If yes, return `v`.
7. If neither node is present, add both nodes to the set.
8. Continue until the center node is found.

## Python Code

```python
class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        seen=set()
        for u,v in edges:
            if u in seen:
                return u
            if v in seen:
                return v
            seen.add(u)
            seen.add(v)
```

## Code Explanation

- `seen = set()` – Creates an empty set to store the visited nodes.
- `for u, v in edges:` – Traverses each edge in the graph.
- `if u in seen:` – Checks whether the first node has already appeared.
- `return u` – Returns the node if it has already appeared.
- `if v in seen:` – Checks whether the second node has already appeared.
- `return v` – Returns the node if it has already appeared.
- `seen.add(u)` – Adds the first node to the set.
- `seen.add(v)` – Adds the second node to the set.

## Dry Run

**Input:**

```python
edges = [[1, 2], [2, 3], [4, 2]]
```

Initially:

```python
seen = set()
```

**Step 1: First edge [1, 2]**

- Check whether `1` is in `seen` → No.
- Check whether `2` is in `seen` → No.
- Add both nodes.

```python
seen = {1, 2}
```

**Step 2: Second edge [2, 3]**

- Check whether `2` is in `seen` → Yes.
- Return `2`.

**Output:**

```python
2
```

Therefore, the center node is `2`.

## Complexity Analysis

**Time Complexity: O(1)**

- A star graph has one center node connected to every other node.
- The center must appear in the first two edges.
- Therefore, the algorithm checks at most two edges.
- Set lookup and insertion take O(1) average time.

**Space Complexity: O(1)**

- The algorithm stores at most two nodes in the set before finding the center.
- Therefore, it uses constant extra space.

## Key Takeaway

In a star graph, the central node is common to every edge. By using a hash set, we can identify the first repeated node and find the center efficiently without traversing the entire graph.
