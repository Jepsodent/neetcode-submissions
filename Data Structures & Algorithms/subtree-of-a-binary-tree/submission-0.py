# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if not subRoot: 
            return True
        if not root: 
            return False

        def dfs(curr, currSubRoot):
            if not curr and not currSubRoot: 
                return True
            if not curr or not currSubRoot or curr.val != currSubRoot.val: 
                return False
            
            return dfs(curr.left, currSubRoot.left) and dfs(curr.right, currSubRoot.right)
        
        return dfs(root, subRoot) or self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)
        