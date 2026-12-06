# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow = head
        fast = head.next

        while fast and fast.next:
            fast = fast.next.next
            slow = slow.next

        l1 = head
        l2 = slow.next
        slow.next = None

        def add_first(th, node):
            if th == None:
                th = node
            else:
                node.next = th
                th = node
            return th

        def reverseLinkedList(head):
            curr = head
            th = None
            while curr:
                forward = curr.next
                curr.next = None
                th = add_first(th, curr)
                curr = forward
            return th

        l2 = reverseLinkedList(l2)

        def mergeTwoLists(l1, l2, flag):
            if l1 == None:
                return l2
            if l2 == None:
                return l1
            if flag:
                l1.next = mergeTwoLists(l1.next, l2, not flag)
                return l1
            else:
                l2.next = mergeTwoLists(l1, l2.next, not flag)
                return l2

        mergeTwoLists(l1, l2, True)
            