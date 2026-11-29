# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def helper(self, root: Optional[TreeNode], lower: int, upper: int) -> bool:
        if (not root):
            return True
        if (root.val > lower and root.val < upper):
            return (self.helper(root.left, lower, root.val) and self.helper(root.right, root.val, upper))
        else:
            return False
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        return self.helper(root, -1001, 1001)
        

                