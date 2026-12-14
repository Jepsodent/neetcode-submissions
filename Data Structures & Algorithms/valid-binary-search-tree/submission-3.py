# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        

        def dfs(curr, minValue, maxValue): 
            if not curr: 
                return True
            if not(curr.val < maxValue and curr.val > minValue): 
                return False
                
            left = dfs(curr.left, minValue, curr.val)
            right = dfs(curr.right, curr.val, maxValue)
            return left and right

        return dfs(root, -1000000000 ,1000000000 )

    