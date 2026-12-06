"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head:
            return None
        curr = head
        while curr:
            curr_copy = Node(curr.val)
            curr_copy.next = curr.next
            curr.next = curr_copy
            curr = curr_copy.next
        
        curr = head
        while curr:
            curr.next.random = curr.random.next if curr.random else None
            curr = curr.next.next

        copy_head = head.next
        original, copy = head, head.next
        while original and copy:
            original_temp, copy_temp = original.next.next if original.next else None, copy.next.next if copy.next else None
            original.next = original.next.next if original.next else None
            copy.next = copy.next.next if copy.next else None
            original = original_temp
            copy = copy_temp
        return copy_head
        