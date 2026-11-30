# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def interleave(self, list1, list2):
        if list1 == None:
            return list2
        elif list2 == None:
            return list1
        tail = list1.next
        list1.next = self.interleave(list2, tail)
        return list1
    def reverse(self, list1):
        prev = None
        current = list1
  
        while current != None:
            nxt = current.next
            current.next = prev
            prev = current
            current = nxt
        return prev
    def reorderList(self, head: Optional[ListNode]) -> None:
        current = head
        count = 0
        while current != None:
            count += 1
            current = current.next
        curr = head
        for i in range(count // 2):
            curr = curr.next
        secondhalf = curr.next
        curr.next = None
        head = self.interleave(head, self.reverse(secondhalf))
        