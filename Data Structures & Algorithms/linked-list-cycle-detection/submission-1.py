# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        if not head:
            return False
        if not head.next:
            return False
        t = head
        r = head.next.next
        while t and r:
            if t == r:
                return True
            if not r.next:
                return False
            t = t.next
            r = r.next.next
        return False
            
        