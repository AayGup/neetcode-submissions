# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def helper(self, root: Optional[TreeNode]) -> [int,int]:
        if not root:
            return 0,0
        l_h,l_d = self.helper(root.left)
        r_h,r_d = self.helper(root.right)
        return max(l_h, r_h) + 1, max(l_d, r_d, l_h + r_h)

    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        return self.helper(root)[1]
