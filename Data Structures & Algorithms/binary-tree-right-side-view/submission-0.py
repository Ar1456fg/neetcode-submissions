# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if (root == None):
            return []
        else:
            (xs, ys) = (self.levelOrder(root.left), self.levelOrder(root.right))
            for index in range(min(len(xs),len(ys))):
                xs[index] += ys[index]
            if (len(ys) > len(xs)):
                for index in range(len(xs), len(ys)):
                    xs.append(ys[index])
            return [[root.val]] + xs
    def getlast(self, xs: List[int]) -> int:
        return xs[-1]
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        x = map(self.getlast, self.levelOrder(root))
        return list(x)
        