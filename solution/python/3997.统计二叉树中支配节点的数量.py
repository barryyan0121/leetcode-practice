"""3997. 统计二叉树中支配节点的数量"""

from __future__ import annotations


class TreeNode:
    def __init__(
        self,
        val: int = 0,
        left: TreeNode | None = None,
        right: TreeNode | None = None,
    ) -> None:
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def countDominantNodes(self, root: TreeNode | None) -> int:
        ans = 0

        def dfs(node: TreeNode | None) -> int:
            nonlocal ans
            if node is None:
                return -1
            left_max = dfs(node.left)
            right_max = dfs(node.right)
            sub_max = max(node.val, left_max, right_max)
            if node.val == sub_max:
                ans += 1
            return sub_max

        dfs(root)
        return ans


def _build_tree(vals: list[int | None]) -> TreeNode | None:
    if not vals or vals[0] is None:
        return None
    nodes = [TreeNode(v) if v is not None else None for v in vals]
    for i, node in enumerate(nodes):
        if node is not None:
            li = 2 * i + 1
            ri = 2 * i + 2
            if li < len(nodes):
                node.left = nodes[li]
            if ri < len(nodes):
                node.right = nodes[ri]
    return nodes[0]


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([5, 3, 8, 2, 4, 7, 1], 5),
        ([1, 2, 3, 1, 2], 4),
    ]
    for idx, (vals, expected) in enumerate(test_cases):
        result = sol.countDominantNodes(_build_tree(vals))
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
