# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

from typing import Optional

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head:
            return head

        prev = None
        while head.next:
            nxt = head.next
            head.next = prev
            prev = head
            head = nxt

        head.next = prev

        return head





        # print(head.val)
        # print(nxt.val, nxt.next.val, nxt.next.next.val)