# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:

    def __init__(self):
        self.ret = 0
    def goodNodes(self, root: TreeNode) -> int:
        def dfs(root, prevMax):
            if not root:
                return
            
            print(root.val)
            print(prevMax)
            
            if root.val >= prevMax:
                self.ret += 1
            print(self.ret)
            print("---------")
            dfs(root.left, max(root.val, prevMax))
            dfs(root.right, max(root.val, prevMax))
            return 
        dfs(root, -float("inf"))
        return self.ret
            

        