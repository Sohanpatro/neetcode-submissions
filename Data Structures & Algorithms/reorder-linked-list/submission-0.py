# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        tail = head
        if not tail or not tail.next:
            return # tail

        # if not tail.next.next

        while tail.next.next:
            tail = tail.next
            
        realTail = tail.next
        tail.next = None
        tail = realTail

        temp = head.next
        head.next = tail
        self.reorderList(temp)
        tail.next = temp