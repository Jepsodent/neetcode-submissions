# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        seen =set()
        curr = head
        if not head: 
            return False
        while curr.next is not None: 
            if curr in seen: 
                return True
            seen.add(curr)
            curr = curr.next

        return False