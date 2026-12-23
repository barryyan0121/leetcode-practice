"""2415. 反转二叉树的奇数层"""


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
    def reverseOddLevels(self, root: TreeNode | None) -> TreeNode | None:
        if not root:
            return None
        level = [root]
        depth = 0
        while level:
            if depth % 2 == 1:
                l, r = 0, len(level) - 1
                while l < r:
                    level[l].val, level[r].val = level[r].val, level[l].val
                    l += 1
                    r -= 1
            nxt: list[TreeNode] = []
            for node in level:
                if node.left:
                    nxt.append(node.left)
                if node.right:
                    nxt.append(node.right)
            level = nxt
            depth += 1
        return root


def _level_order(root: TreeNode | None) -> list[int]:
    if not root:
        return []
    res: list[int] = []
    q = [root]
    for node in q:
        res.append(node.val)
        if node.left:
            q.append(node.left)
        if node.right:
            q.append(node.right)
    return res


if __name__ == "__main__":
    sol = Solution()
    t1 = TreeNode(
        2,
        TreeNode(3, TreeNode(8), TreeNode(13)),
        TreeNode(5, TreeNode(21), TreeNode(34)),
    )
    t2 = TreeNode(7, TreeNode(13), TreeNode(11))
    test_cases = [
        (t1, [2, 5, 3, 8, 13, 21, 34]),
        (t2, [7, 11, 13]),
    ]
    for i, (root, expected) in enumerate(test_cases):
        result = _level_order(sol.reverseOddLevels(root))
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
