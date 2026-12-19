"""1465. 切割后面积最大的蛋糕"""


class Solution:
    def maxArea(
        self,
        h: int,
        w: int,
        horizontalCuts: list[int],
        verticalCuts: list[int],
    ) -> int:
        mod = 10**9 + 7
        hc = sorted(horizontalCuts)
        vc = sorted(verticalCuts)
        max_h = max(
            [hc[0], h - hc[-1]] + [hc[i] - hc[i - 1] for i in range(1, len(hc))]
        )
        max_w = max(
            [vc[0], w - vc[-1]] + [vc[i] - vc[i - 1] for i in range(1, len(vc))]
        )
        return (max_h * max_w) % mod


if __name__ == "__main__":
    test_cases = [
        ((5, 4, [1, 2, 4], [1, 3]), 4),
        ((5, 4, [3, 1], [1]), 6),
        ((5, 4, [3], [3]), 9),
    ]
    for _, (args, expected) in enumerate(test_cases):
        assert Solution().maxArea(*args) == expected
