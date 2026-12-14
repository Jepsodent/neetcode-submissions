# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def dfs(curr, maxVal): 
            if not curr :
                return 0
            good = 0 
            if curr.val >= maxVal: 
                good = 1
            maxVal = max(maxVal, curr.val)
            left_count = dfs(curr.left, maxVal)        
            right_count = dfs(curr.right, maxVal)

            return good + left_count + right_count
        
        return dfs(root,root.val)
