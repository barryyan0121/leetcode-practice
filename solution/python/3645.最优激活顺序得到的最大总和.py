"""3645. 最优激活顺序得到的最大总和"""

from collections import defaultdict


class Solution:
    def maxTotal(self, value: list[int], limit: list[int]) -> int:
        groups: dict[int, list[int]] = defaultdict(list)
        for v, lim in zip(value, limit):
            groups[lim].append(v)
        ans = 0
        for lim, vals in groups.items():
            vals.sort(reverse=True)
            ans += sum(vals[:lim])
        return ans


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([3, 5, 8], [2, 1, 3], 16),
        ([4, 2, 6], [1, 1, 1], 6),
        ([4, 1, 5, 2], [3, 3, 2, 3], 12),
    ]
    for idx, (value, limit, expected) in enumerate(test_cases):
        result = solution.maxTotal(value, limit)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
