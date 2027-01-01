# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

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
        
