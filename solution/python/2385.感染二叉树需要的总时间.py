"""2385. 感染二叉树需要的总时间"""

from collections import defaultdict, deque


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
    def amountOfTime(self, root: TreeNode | None, start: int) -> int:
        if not root:
            return 0
        adj: dict[int, list[int]] = defaultdict(list)
        stack = [root]
        while stack:
            node = stack.pop()
            if node.left:
                adj[node.val].append(node.left.val)
                adj[node.left.val].append(node.val)
                stack.append(node.left)
            if node.right:
                adj[node.val].append(node.right.val)
                adj[node.right.val].append(node.val)
                stack.append(node.right)

        q: deque[tuple[int, int]] = deque([(start, 0)])
        visited = {start}
        ans = 0
        while q:
            u, d = q.popleft()
            if d > ans:
                ans = d
            for v in adj[u]:
                if v not in visited:
                    visited.add(v)
                    q.append((v, d + 1))
        return ans


if __name__ == "__main__":
    sol = Solution()
    t1 = TreeNode(
        1,
        TreeNode(5, None, TreeNode(4, TreeNode(9), TreeNode(2))),
        TreeNode(3, TreeNode(10), TreeNode(6)),
    )
    t2 = TreeNode(1)
    test_cases = [
        (t1, 3, 4),
        (t2, 1, 0),
    ]
    for i, (root, start, expected) in enumerate(test_cases):
        result = sol.amountOfTime(root, start)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
