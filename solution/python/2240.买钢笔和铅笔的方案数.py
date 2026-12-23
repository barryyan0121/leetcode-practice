"""2240. 买钢笔和铅笔的方案数"""


class Solution:
    def waysToBuyPensPencils(self, total: int, cost1: int, cost2: int) -> int:
        ans = 0
        for p in range(0, total + 1, cost1):
            ans += (total - p) // cost2 + 1
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (20, 10, 5, 9),
        (5, 10, 10, 1),
    ]
    for i, (total, c1, c2, expected) in enumerate(test_cases):
        result = sol.waysToBuyPensPencils(total, c1, c2)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
