"""2476. 二叉搜索树最近节点查询"""

from bisect import bisect_left


class TreeNode:
    def __init__(
        self,
        val: int = 0,
        left: "TreeNode | None" = None,
        right: "TreeNode | None" = None,
    ):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def closestNodes(
        self, root: TreeNode | None, queries: list[int]
    ) -> list[list[int]]:
        vals: list[int] = []
        stack: list[TreeNode] = []
        cur = root
        while cur or stack:
            while cur:
                stack.append(cur)
                cur = cur.left
            cur = stack.pop()
            vals.append(cur.val)
            cur = cur.right

        n = len(vals)
        ans: list[list[int]] = []
        for q in queries:
            idx = bisect_left(vals, q)
            if idx < n and vals[idx] == q:
                ans.append([q, q])
            else:
                lo = vals[idx - 1] if idx > 0 else -1
                hi = vals[idx] if idx < n else -1
                ans.append([lo, hi])
        return ans


if __name__ == "__main__":
    sol = Solution()
    t1 = TreeNode(
        6,
        TreeNode(2, TreeNode(1), TreeNode(4)),
        TreeNode(13, TreeNode(9), TreeNode(15, TreeNode(14))),
    )
    t2 = TreeNode(4, None, TreeNode(9))
    test_cases = [
        (t1, [2, 5, 16], [[2, 2], [4, 6], [15, -1]]),
        (t2, [3], [[-1, 4]]),
    ]
    for i, (root, queries, expected) in enumerate(test_cases):
        result = sol.closestNodes(root, queries)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
