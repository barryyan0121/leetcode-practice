"""1240. 铺瓷砖"""


class Solution:
    def tilingRectangle(self, n: int, m: int) -> int:
        if n == m:
            return 1
        if n > m:
            n, m = m, n

        heights = [0] * m
        best = n * m

        def dfs(count: int) -> None:
            nonlocal best
            if count >= best:
                return

            min_h = n
            left = -1
            for i in range(m):
                if heights[i] < min_h:
                    min_h = heights[i]
                    left = i

            if left == -1:
                best = count
                return

            right = left
            while right < m and heights[right] == min_h:
                right += 1
            max_side = min(right - left, n - min_h)

            for side in range(max_side, 0, -1):
                for i in range(left, left + side):
                    heights[i] += side
                dfs(count + 1)
                for i in range(left, left + side):
                    heights[i] -= side

        dfs(0)
        return best


if __name__ == "__main__":
    test_cases = [
        ((2, 3), 3),
        ((5, 8), 5),
        ((11, 13), 6),
    ]
    for _, (args, expected) in enumerate(test_cases):
        assert Solution().tilingRectangle(*args) == expected
