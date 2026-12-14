# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rob(self, root: TreeNode | None) -> int:
        def dp(root):
            if not root: return [0,0]
            left = dp(root.left)
            right = dp(root.right)

            notRob = max(left[0],left[1])+max(right[0],right[1])
            rob = root.val + left[0]+right[0]

            return [notRob,rob]
        return max(dp(root))




        