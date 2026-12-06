# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def __init__(self):
        self.temp_head = None
        self.temp_tail = None

    def add_first(self, curr: ListNode)->None:
        if self.temp_head == None:
            self.temp_head = curr
            self.temp_tail = curr
        else:
            curr.next = self.temp_head
            self.temp_head = curr

    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        curr = head
        while curr:
            forward = curr.next
            curr.next = None
            self.add_first(curr)
            curr = forward
        return self.temp_head


