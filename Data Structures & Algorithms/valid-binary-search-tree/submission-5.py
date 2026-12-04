# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        
        leftRes = self.helper(root.left, root.val, float("-inf"))
        rightRes = self.helper(root.right, float("inf"), root.val)
        return leftRes and rightRes

    def helper(self, root, upperBound, lowerBound):
        leftRes = True
        rightRes = True
        if root:
            if root.val >= upperBound or root.val <= lowerBound:
                return False
            if root.left:
                leftRes = self.helper(root.left, root.val, lowerBound)
            if root.right:
                rightRes = self.helper(root.right, upperBound, root.val)
        
        
        return leftRes and rightRes
        

        