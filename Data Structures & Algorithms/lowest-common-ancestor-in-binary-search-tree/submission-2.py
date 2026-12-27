# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        queue = deque()
        queue.append(root)
        while queue:
            cur = queue.popleft()
            if cur is None:
                return None
            if cur.val == p.val or cur.val == q.val:
                return cur
            elif cur.val > p.val and cur.val > q.val:
                queue.append(cur.left)
            elif cur.val < p.val and cur.val < q.val:
                queue.append(cur.right)
            else:
                return cur
        
        return None