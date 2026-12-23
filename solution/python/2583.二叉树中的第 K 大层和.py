"""2583. 二叉树中的第 K 大层和"""

from collections import deque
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
    def kthLargestLevelSum(self, root: Optional[TreeNode], k: int) -> int:
        if not root:
            return -1
        sums: list[int] = []
        q = deque([root])
        while q:
            level_sum = 0
            for _ in range(len(q)):
                node = q.popleft()
                level_sum += node.val
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
            sums.append(level_sum)
        if len(sums) < k:
            return -1
        sums.sort(reverse=True)
        return sums[k - 1]


def build_tree(vals: list[Optional[int]]) -> Optional[TreeNode]:
    if not vals or vals[0] is None:
        return None
    root = TreeNode(vals[0])
    q = deque([root])
    i = 1
    while q and i < len(vals):
        node = q.popleft()
        if i < len(vals) and vals[i] is not None:
            node.left = TreeNode(vals[i])
            q.append(node.left)
        i += 1
        if i < len(vals) and vals[i] is not None:
            node.right = TreeNode(vals[i])
            q.append(node.right)
        i += 1
    return root


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([5, 8, 9, 2, 1, 3, 7, 4, 6], 2, 13),
        ([1, 2, None, 3], 1, 3),
    ]
    for idx, (vals, k, expected) in enumerate(test_cases):
        result = solution.kthLargestLevelSum(build_tree(vals), k)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
