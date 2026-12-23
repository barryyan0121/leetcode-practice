"""2236. 判断根结点是否等于子结点之和"""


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
    def checkTree(self, root: TreeNode | None) -> bool:
        assert root is not None and root.left is not None and root.right is not None
        return root.val == root.left.val + root.right.val


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (TreeNode(10, TreeNode(4), TreeNode(6)), True),
        (TreeNode(5, TreeNode(3), TreeNode(1)), False),
    ]
    for i, (root, expected) in enumerate(test_cases):
        result = sol.checkTree(root)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
