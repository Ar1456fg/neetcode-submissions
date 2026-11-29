# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if (root != None):
            rightsbt = root.right
            root.right = self.invertTree(root.left)
            root.left = self.invertTree(rightsbt)
            return root
        else:
            return None
        