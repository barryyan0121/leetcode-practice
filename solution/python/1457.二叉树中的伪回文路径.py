"""1457. 二叉树中的伪回文路径"""

from typing import Optional


class TreeNode:
    def __init__(
        self,
        val: int = 0,
        left: Optional["TreeNode"] = None,
        right: Optional["TreeNode"] = None,
    ):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def pseudoPalindromicPaths(self, root: Optional[TreeNode]) -> int:
        def dfs(node: Optional[TreeNode], mask: int) -> int:
            if not node:
                return 0
            mask ^= 1 << node.val
            if not node.left and not node.right:
                return 1 if (mask & (mask - 1)) == 0 else 0
            return dfs(node.left, mask) + dfs(node.right, mask)

        return dfs(root, 0)


if __name__ == "__main__":
    t1 = TreeNode(
        2, TreeNode(3, TreeNode(3), TreeNode(1)), TreeNode(1, None, TreeNode(1))
    )
    t2 = TreeNode(
        2,
        TreeNode(1, TreeNode(1), TreeNode(3, None, TreeNode(1))),
        TreeNode(1),
    )
    t3 = TreeNode(9)
    test_cases = [
        (t1, 2),
        (t2, 1),
        (t3, 1),
    ]
    for _, (root, expected) in enumerate(test_cases):
        assert Solution().pseudoPalindromicPaths(root) == expected
