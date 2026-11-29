# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head:
            nextnode = head.next
        current = head
        previous = None
        while (current != None):
            current.next = previous
            previous = current
            current = nextnode
            if nextnode:
                nextnode = nextnode.next
        return previous
            
        