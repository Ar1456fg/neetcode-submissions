# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    '''def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if (root == None):
            return []
        else:
            (xs, ys) = (self.levelOrder(root.left), self.levelOrder(root.right))
            for index in range(min(len(xs),len(ys))):
                xs[index] += ys[index]
            if (len(ys) > len(xs)):
                for index in range(len(xs), len(ys)):
                    xs.append(ys[index])
            return [[root.val]] + xs'''
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        q = []
        q.append(root)
        out = []

        while (q != []):
            level_size = len(q)
            level = []
            for _ in range(level_size):
                
                node = q.pop(0)
                if node:
                    level.append(node.val)
                
                    if node.left:
                        q.append(node.left)

                    if node.right:
                        q.append(node.right)
            if (level != []):
                out.append(level)
        return out

