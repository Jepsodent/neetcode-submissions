# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:

        depth = 0

        def depthSearch(curr, quantity): 
            nonlocal depth
            if not curr: 
                return 
            quantity += 1
            depth = max(quantity, depth)
            depthSearch(curr.left, quantity)
            depthSearch(curr.right, quantity)

        depthSearch(root, 0)

        return depth