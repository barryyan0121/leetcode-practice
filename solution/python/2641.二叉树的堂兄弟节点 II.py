"""2641. 二叉树的堂兄弟节点 II"""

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
    def replaceValueInTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root:
            return None
        root.val = 0
        level = [root]
        while level:
            next_level: list[TreeNode] = []
            next_sum = 0
            for node in level:
                if node.left:
                    next_level.append(node.left)
                    next_sum += node.left.val
                if node.right:
                    next_level.append(node.right)
                    next_sum += node.right.val
            for node in level:
                child_sum = (node.left.val if node.left else 0) + (
                    node.right.val if node.right else 0
                )
                if node.left:
                    node.left.val = next_sum - child_sum
                if node.right:
                    node.right.val = next_sum - child_sum
            level = next_level
        return root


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


def tree_to_list(root: Optional[TreeNode]) -> list[Optional[int]]:
    if not root:
        return []
    res: list[Optional[int]] = []
    q: deque[Optional[TreeNode]] = deque([root])
    while q:
        node = q.popleft()
        if node is None:
            res.append(None)
        else:
            res.append(node.val)
            q.append(node.left)
            q.append(node.right)
    while res and res[-1] is None:
        res.pop()
    return res


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([5, 4, 9, 1, 10, None, 7], [0, 0, 0, 7, 7, None, 11]),
        ([3, 1, 2], [0, 0, 0]),
    ]
    for idx, (vals, expected) in enumerate(test_cases):
        result = tree_to_list(solution.replaceValueInTree(build_tree(vals)))
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
