# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        max_value = root.val
        self.counter = 0
        self.helper(root, max_value)
        return self.counter

    def helper(self, root, max_value):


        if root.val >= max_value:
            self.counter += 1
            max_value = root.val

        if root.left:
            self.helper(root.left, max_value)
        if root.right:
            self.helper(root.right, max_value)

