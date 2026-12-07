# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def debug(self, node): 
        curr = node 
        debugList = []
        while curr: 
            debugList.append(curr.val)
            curr = curr.next
        print(debugList)
    

    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        curr = head
        prev = None
        while curr: 
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        dummy = ListNode(0, prev)
        prevRemove = dummy
        remove = prev
        for i in range(1, n): 
            prevRemove = remove
            remove = remove.next

        prevRemove.next = remove.next   

        reversedAns = dummy.next
        prevReversedAns = None
        while reversedAns: 
            nxt = reversedAns.next
            reversedAns.next = prevReversedAns
            prevReversedAns = reversedAns
            reversedAns = nxt
        
        return prevReversedAns