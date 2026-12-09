# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def insertionSortList(self, head: ListNode | None) -> ListNode | None:
        if head is None or head.next is None:
            return head
        temp=ListNode(0)
        temp.next=head
        prev=head
        curr=head.next
        while curr:
            if prev.val<=curr.val:
                prev=curr
                curr=curr.next
                continue

            dummy=temp
            while dummy.next.val<=curr.val:
                dummy=dummy.next

            prev.next=curr.next #remoove curr from pos
            #curr insertion
            curr.next=dummy.next 
            dummy.next=curr 
            curr=prev.next    
        return temp.next
            
