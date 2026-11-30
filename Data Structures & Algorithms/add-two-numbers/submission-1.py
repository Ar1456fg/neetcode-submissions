# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbersCarry(self, l1: Optional[ListNode], l2: Optional[ListNode], carry: int):
        if not l1 and not l2:
            if carry != 0:
                return ListNode(carry, None)
            return None
        elif not l1 and l2:
            out = l2.val + carry
            digit = out % 10
            carrynext = out // 10
            if carrynext != 0:
                l2.next = self.addTwoNumbersCarry(ListNode(carrynext, None), l2.next, 0)
            l2.val = digit
            return l2
        elif l1 and not l2:
            out = l1.val + carry
            digit = out % 10
            carrynext = out // 10
            if carrynext != 0:
                l1.next = self.addTwoNumbersCarry(ListNode(carrynext, None), l1.next, 0)
            l1.val = digit
            return l1
        else:
            out = l1.val + l2.val + carry
            digit = out % 10
            carrynext = out // 10
            return ListNode(digit, self.addTwoNumbersCarry(l1.next, l2.next, carrynext))
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        return self.addTwoNumbersCarry(l1, l2, 0)
        