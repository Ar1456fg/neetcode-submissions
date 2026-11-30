# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        curr = head
        count = 0
        while curr != None:
            count += 1
            curr = curr.next
        prev = None
        current = head
        for i in range(count - n):
            prev = current
            current = current.next
        if not prev:
            return current.next
        prev.next = current.next
        current.next = None
        return head