"""2331. 计算布尔二叉树的值"""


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
    def evaluateTree(self, root: TreeNode | None) -> bool:
        assert root is not None
        if root.val == 0:
            return False
        if root.val == 1:
            return True
        if root.val == 2:
            return self.evaluateTree(root.left) or self.evaluateTree(root.right)
        return self.evaluateTree(root.left) and self.evaluateTree(root.right)


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (TreeNode(2, TreeNode(1), TreeNode(3, TreeNode(0), TreeNode(1))), True),
        (TreeNode(0), False),
    ]
    for i, (root, expected) in enumerate(test_cases):
        result = sol.evaluateTree(root)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
