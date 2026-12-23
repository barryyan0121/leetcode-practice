"""2580. 统计将重叠区间合并成组的方案数"""


class Solution:
    def countWays(self, ranges: list[list[int]]) -> int:
        mod = 10**9 + 7
        ranges.sort()
        groups = 0
        max_r = -1
        for l, r in ranges:
            if l > max_r:
                groups += 1
            if r > max_r:
                max_r = r
        return pow(2, groups, mod)


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([[6, 10], [5, 15]], 2),
        ([[1, 3], [10, 20], [2, 5], [4, 8]], 4),
    ]
    for idx, (ranges, expected) in enumerate(test_cases):
        result = solution.countWays([r[:] for r in ranges])
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
