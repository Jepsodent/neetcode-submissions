# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        isSame = True

        def dfs(currP, currQ):
            nonlocal isSame
            if not currP and not currQ: 
                return 
            if not currP or not currQ: 
                isSame = False
                return 
            if currP and currQ and currP.val != currQ.val: 
                isSame = False
                return 
            dfs(currP.left, currQ.left)
            dfs(currP.right, currQ.right)
            return 

        dfs(p, q)
        return isSame
