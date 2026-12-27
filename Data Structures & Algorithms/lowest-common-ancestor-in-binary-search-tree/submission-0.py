# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        v = root.val
        p_val = p.val
        q_val = q.val
        if v == p_val or v == q:
            return root

        if v>p_val and v>q_val:
            return self.lowestCommonAncestor(root.left,p,q)
        elif v<p_val and v<q_val:
            return self.lowestCommonAncestor(root.right,p,q)
        else:
            return root