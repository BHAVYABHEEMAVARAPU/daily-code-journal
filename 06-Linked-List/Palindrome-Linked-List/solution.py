# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: ListNode | None) -> bool:
        l=[]
        curr=head
        while curr:
            if curr:
                l.append(curr.val)
            curr=curr.next
        if l==l[::-1]:
            return True
        return False
