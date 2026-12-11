# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        # pointerList = []
        if not head:
            return False

        for i in range(1001):
            if not head:
                return False
            head = head.next
        return True