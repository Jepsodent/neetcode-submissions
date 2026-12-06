# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def debug(self, node:ListNode): 
        curr = node
        debug_list = []
        while curr: 
            debug_list.append(curr.val)
            curr = curr.next
        print(debug_list)

    def reorderList(self, head: Optional[ListNode]) -> None:
        left,  right = head , head.next

        while right and right.next: 
            left = left.next
            right = right.next.next
        
        second = left.next
        left.next = None
        prevRev = None
        while second: 
            nxt = second.next
            second.next = prevRev
            prevRev= second
            second =nxt
        dummy = ListNode()
        tail = dummy
        while head and prevRev: 
            tail.next = head
            head = head.next
            tail = tail.next
            tail.next = prevRev
            prevRev = prevRev.next
            tail = tail.next
        tail.next = head if head else prevRev
        

        

            
            

        

        