# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:

        res = 0

        def recurse(node,max_value):
            if not node:
                return

            nonlocal res

            if node.val >= max_value:
                res+=1

            max_value = max(max_value,node.val)

            recurse(node.left,max_value)
            recurse(node.right,max_value)


        recurse(root,root.val)

        return res

        