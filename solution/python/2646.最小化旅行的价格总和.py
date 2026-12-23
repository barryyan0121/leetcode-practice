"""2646. 最小化旅行的价格总和"""


class Solution:
    def minimumTotalPrice(
        self,
        n: int,
        edges: list[list[int]],
        price: list[int],
        trips: list[list[int]],
    ) -> int:
        g: list[list[int]] = [[] for _ in range(n)]
        for u, v in edges:
            g[u].append(v)
            g[v].append(u)

        cnt = [0] * n
        for start, end in trips:

            def find_path(u: int, p: int) -> bool:
                if u == end:
                    cnt[u] += 1
                    return True
                for v in g[u]:
                    if v != p and find_path(v, u):
                        cnt[u] += 1
                        return True
                return False

            find_path(start, -1)

        def dfs(u: int, p: int) -> tuple[int, int]:
            not_halved = price[u] * cnt[u]
            halved = (price[u] // 2) * cnt[u]
            for v in g[u]:
                if v != p:
                    nh, h = dfs(v, u)
                    not_halved += min(nh, h)
                    halved += nh
            return not_halved, halved

        return min(dfs(0, -1))


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        (
            4,
            [[0, 1], [1, 2], [1, 3]],
            [2, 2, 10, 6],
            [[0, 3], [2, 1], [2, 3]],
            23,
        ),
        (2, [[0, 1]], [2, 2], [[0, 0]], 1),
    ]
    for idx, (n, edges, price, trips, expected) in enumerate(test_cases):
        result = solution.minimumTotalPrice(n, edges, price, trips)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
