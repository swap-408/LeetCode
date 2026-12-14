# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rob(self, root: TreeNode | None) -> int:
        @cache
        def dp(root,take):
            if not root: return 0
            money = 0
            leftno = dp(root.left,0)
            rightno = dp(root.right,0)
            money = leftno +rightno
            if take == 0:
                leftyes = dp(root.left,1)
                rightyes = dp(root.right,1)
                
                money = max(money,root.val+leftyes+rightyes)

            return money
        return dp(root,0)




        