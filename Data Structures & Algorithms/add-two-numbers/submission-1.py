# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        def addNode(l1: Optional[ListNode], l2: Optional[ListNode], carry: int) -> Optional[ListNode]:
            if l1 is None and l2 is None and carry == 0:
                return None

            v1: int = l1.val if l1 else 0
            v2: int = l2.val if l2 else 0
            val: int = v1 + v2 + carry

            node: ListNode = ListNode(val % 10)
            node.next = addNode(l1.next if l1 else None, l2.next if l2 else None, val // 10)

            return node

        return addNode(l1, l2, 0)