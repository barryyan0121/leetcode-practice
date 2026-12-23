"""2011. 执行操作后的变量值"""


class Solution:
    def finalValueAfterOperations(self, operations: list[str]) -> int:
        return sum(1 if "+" in op else -1 for op in operations)


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (["--X", "X++", "X++"], 1),
        (["++X", "++X", "X++"], 3),
        (["X++", "++X", "--X", "X--"], 0),
    ]
    for i, (ops, expected) in enumerate(test_cases):
        result = sol.finalValueAfterOperations(ops)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
