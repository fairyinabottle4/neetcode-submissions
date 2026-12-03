# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:

    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.d = 0
        if not root:
            return 0
        depth = self.maxDepth(root)
        
        return self.d
    
    def maxDepth(self, root):
        if not root:
            return 0
        
        leftDepth = self.maxDepth(root.left)
        rightDepth = self.maxDepth(root.right)
        
        self.d = max(self.d, leftDepth + rightDepth) 

        return 1 + max(leftDepth, rightDepth)
        