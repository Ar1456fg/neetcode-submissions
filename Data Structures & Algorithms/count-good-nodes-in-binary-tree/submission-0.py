# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def helper(self, root: TreeNode, maxParent: Int) -> int:
        goodnodes = 0
        if (not root):
            return 0
        if root.val >= maxParent:
            maxParent = root.val
            goodnodes += 1
        return goodnodes + self.helper(root.right, maxParent) + self.helper(root.left, maxParent)


    def goodNodes(self, root: TreeNode) -> int:
        return self.helper(root, -101)
        