# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        res = root.val

        def helper(root):
            # this is the base case. If a node does not have any children, we do not add anything to the parent
            if not root:
                return 0
            nonlocal res
            # this is an example of post order traversal. You calculate the left and right children first before processing the node value. 
            leftMax = helper(root.left)
            rightMax = helper(root.right)

            # this is mitigate the problem of negative numbers
            leftMax = max(0, leftMax)
            rightMax = max(0, rightMax)

            # compute max path if both right and left children exist, because then this is a valid path, and a possible result. 
            res = max(res, root.val + leftMax + rightMax)

            # however, what you return to the parent, it is only interested in one of the children, for the parent to be a valid path itself. 
            return root.val + max(leftMax, rightMax)
        
        helper(root)

        return res