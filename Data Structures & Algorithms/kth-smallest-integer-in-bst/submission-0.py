# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:

        self.arr = []
        self.helper(root)
        res = self.arr[k-1]
        return res
    def helper(self, root):
        if root.left:
            self.helper(root.left)
        self.arr.append(root.val)
        if root.right:
            self.helper(root.right)
