# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:

    def __init__(self):
        self.ret = False
    
    def isSameTree(self, p, q):
            if not p and not q:
                return True
            if (not p and q) or (p and not q):
                return False
            if p.val != q.val:
                return False
            return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)

    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        #from every node in root, run the is same tree algo
        def dfs(root):
            if not root or self.ret:
                return
            verifySubTree = self.isSameTree(root, subRoot)
            if verifySubTree:
                self.ret = True
            dfs(root.left)
            dfs(root.right)
        dfs(root)
        return self.ret
            
        
        

        