"""2673. 使二叉树所有路径值相等的最小代价"""


class Solution:
    def minIncrements(self, n: int, cost: list[int]) -> int:
        ans = 0
        for i in range(n // 2, 0, -1):
            left = cost[2 * i - 1]
            right = cost[2 * i]
            ans += abs(left - right)
            cost[i - 1] += max(left, right)
        return ans


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        (7, [1, 5, 2, 2, 3, 3, 1], 6),
        (3, [5, 3, 3], 0),
    ]
    for idx, (n, cost, expected) in enumerate(test_cases):
        result = solution.minIncrements(n, cost[:])
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
