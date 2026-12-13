# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        dummy = ListNode()
        curr = dummy
        minheap = []

        for index, node in enumerate(lists): 
            if node: 
                heapq.heappush(minheap, (node.val, index, node))
        while minheap: 
            value, index, lowest = heapq.heappop(minheap)
            curr.next = lowest
            curr = curr.next
            if lowest.next: 
                heapq.heappush(minheap, (lowest.next.val, index, lowest.next))

        return dummy.next





