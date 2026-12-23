"""3933. 矩阵中的局部最大值 II"""


class Solution:
    def countLocalMaximums(self, matrix: list[list[int]]) -> int:
        n = len(matrix)
        m = len(matrix[0])
        buckets: dict[int, list[tuple[int, int]]] = {}
        for r in range(n):
            for c in range(m):
                v = matrix[r][c]
                if v > 0:
                    buckets.setdefault(v, []).append((r, c))

        bit = [[0] * (m + 1) for _ in range(n + 1)]

        def add(r: int, c: int) -> None:
            i = r + 1
            while i <= n:
                j = c + 1
                row_bit = bit[i]
                while j <= m:
                    row_bit[j] += 1
                    j += j & -j
                i += i & -i

        def query(r: int, c: int) -> int:
            s = 0
            i = r + 1
            while i > 0:
                j = c + 1
                row_bit = bit[i]
                while j > 0:
                    s += row_bit[j]
                    j -= j & -j
                i -= i & -i
            return s

        def rect_sum(r1: int, c1: int, r2: int, c2: int) -> int:
            r1 = max(0, r1)
            c1 = max(0, c1)
            r2 = min(n - 1, r2)
            c2 = min(m - 1, c2)
            if r1 > r2 or c1 > c2:
                return 0
            res = query(r2, c2)
            if r1 > 0:
                res -= query(r1 - 1, c2)
            if c1 > 0:
                res -= query(r2, c1 - 1)
            if r1 > 0 and c1 > 0:
                res += query(r1 - 1, c1 - 1)
            return res

        ans = 0
        for v in sorted(buckets.keys(), reverse=True):
            cells = buckets[v]
            for r, c in cells:
                cnt1 = rect_sum(r - v, c - v + 1, r + v, c + v - 1)
                cnt2 = rect_sum(r - v + 1, c - v, r + v - 1, c + v)
                if cnt1 == 0 and cnt2 == 0:
                    ans += 1
            for r, c in cells:
                add(r, c)
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (
            [
                [0, 0, 0, 0, 0, 0, 0],
                [0, 0, 0, 0, 0, 0, 0],
                [0, 0, 0, 0, 0, 0, 0],
                [0, 0, 0, 2, 0, 0, 0],
                [0, 0, 0, 0, 0, 0, 0],
                [0, 0, 0, 0, 0, 0, 0],
                [0, 0, 0, 0, 0, 0, 0],
            ],
            1,
        ),
        ([[1, 2], [3, 4]], 1),
        ([[1, 0, 1], [0, 1, 0], [1, 0, 1]], 5),
        ([[1, 1], [1, 1]], 4),
    ]
    for idx, (matrix, expected) in enumerate(test_cases):
        result = sol.countLocalMaximums(matrix)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
