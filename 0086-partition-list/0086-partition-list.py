# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def partition(self, head: ListNode | None, x: int) -> ListNode | None:
        d1=ListNode(0)
        d2=ListNode(0)
        l=d1
        r=d2
        while head:
            if head.val<x:
                l.next=head
                l=l.next
            else:
                r.next=head
                r=r.next
            head=head.next
        r.next=None
        l.next=d2.next
        return d1.next            
        