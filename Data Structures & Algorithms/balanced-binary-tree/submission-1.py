# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        
        balanced = True
        def depth(curr):
            nonlocal balanced
            if not curr: 
                return 0
            leftHeight = depth(curr.left)
            rightHeight = depth(curr.right)
            print(leftHeight, rightHeight)
            if abs(leftHeight - rightHeight) > 1: 
                balanced = False 
                print(balanced)
                
            return 1 + max(leftHeight, rightHeight)

        depth(root)
        print(balanced)
        return balanced

