# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if not root and not subRoot:
            return False
        if not root or not subRoot:
            return False
        if root.val!=subRoot.val:
            return False
        return self.isSubtree(root.left,root.right) or self.isSubtree(subRoot.left,subRoot.right)

    def issame(self,p,q):
        if not p:
            return False
        if self.issame(p and q):
            return True
        return self.issame(p.left,q) or self.issame(p.right,q)
        