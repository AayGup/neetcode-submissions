# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def helper(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        l_h = self.helper(root.left)
        r_h = self.helper(root.right)
        self.dia = max(self.dia, l_h + r_h)
        return max(l_h, r_h) + 1

    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.dia = 0
        self.helper(root)
        return self.dia
