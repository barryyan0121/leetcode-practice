"""1448. 统计二叉树中好节点的数目"""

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
    def goodNodes(self, root: Optional[TreeNode]) -> int:
        def dfs(node: Optional[TreeNode], max_so_far: int) -> int:
            if not node:
                return 0
            good = 1 if node.val >= max_so_far else 0
            next_max = max(max_so_far, node.val)
            return good + dfs(node.left, next_max) + dfs(node.right, next_max)

        return dfs(root, -(10**9))


if __name__ == "__main__":
    t1 = TreeNode(3, TreeNode(1, TreeNode(3)), TreeNode(4, TreeNode(1), TreeNode(5)))
    t2 = TreeNode(3, TreeNode(3, TreeNode(4), TreeNode(2)))
    t3 = TreeNode(1)
    test_cases = [
        (t1, 4),
        (t2, 3),
        (t3, 1),
    ]
    for _, (root, expected) in enumerate(test_cases):
        assert Solution().goodNodes(root) == expected
