# https://leetcode.com/problems/path-sum-ii/
# http://us.jiuzhang.com/problem/path-sum-ii/

"""
Definition of TreeNode:
class TreeNode:
    def __init__(self, val):
        self.val = val
        self.left, self.right = None, None
"""
class Solution:
    # @param {TreeNode} root the root of binary tree
    # @param {int} target an integer
    # @return {int[][]} all valid paths

    def pathSum(self, root, target):
        # Write your code here.
        result = []
        path = []
        self.dfs1(root, 0, target, path, result)

        return result

    def dfs1(self, root, sum, target, path, result):
        if not root:
            return

        path.append(root.val)
        sum += root.val
        if not root.left and not root.right and sum == target:
            result.append(list(path))

        self.dfs1(root.left, sum, target, path, result)
        self.dfs(root.right, sum, target, path, result)
        path.pop()

    def dfs2(self, root, sum, target, path, result):
        if not root:
            return

        sum += root.val
        if not root.left and not root.right and sum == target:
            result.append(path + [root.val])
            return

        self.dfs2(root.left, sum, target, path + [root.val], result)
        self.dfs(root.right, sum, target, path + [root.val], result)


class Solution:
    """
    @param root: the tree
    @param sum: the sum
    @return:  if the tree has a root-to-leaf path
    """
    def pathSum(self, root, sum):
        # Write your code here.
        if root == None:
            return False;
        elif (root.val == sum and root.left == None and root.right == None):
            return True;
        else:
            return self.pathSum(root.left, sum - root.val) or self.pathSum(root.right, sum - root.val);