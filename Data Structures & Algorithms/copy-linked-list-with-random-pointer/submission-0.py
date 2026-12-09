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
        old_to_new = {}

        curr = head
        while curr: 
            copy = Node(curr.val)
            old_to_new[curr] = copy
            curr = curr.next
        
        for curr in old_to_new: 
            copy = old_to_new[curr]
            copy.next = old_to_new.get(curr.next, None)
            copy.random = old_to_new.get(curr.random, None)

        
        return old_to_new.get(head, None)



