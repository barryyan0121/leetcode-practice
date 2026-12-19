"""1637. 两点之间不包含任何点的最宽垂直区域"""


class Solution:
    def maxWidthOfVerticalArea(self, points: list[list[int]]) -> int:
        xs = sorted(p[0] for p in points)
        return max(xs[i] - xs[i - 1] for i in range(1, len(xs)))


if __name__ == "__main__":
    test_cases = [
        ([[8, 7], [9, 9], [7, 4], [9, 7]], 1),
        ([[3, 1], [9, 0], [1, 0], [1, 4], [5, 3], [8, 8]], 3),
    ]
    for _, (points, expected) in enumerate(test_cases):
        assert Solution().maxWidthOfVerticalArea(points) == expected
