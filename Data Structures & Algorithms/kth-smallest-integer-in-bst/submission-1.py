# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def inOrder(self, root: Optional[TreeNode]) -> List[int]:
        if root:
            return self.inOrder(root.left) + [root.val] + self.inOrder(root.right)
        else:
            return []
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        return self.inOrder(root)[k-1]
            