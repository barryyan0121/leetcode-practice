"""3613. 最小化连通分量的最大成本"""


class Solution:
    def minCost(self, n: int, edges: list[list[int]], k: int) -> int:
        if k >= n:
            return 0
        edges.sort(key=lambda e: e[2])
        parent = list(range(n))

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        components = n
        for u, v, w in edges:
            ru, rv = find(u), find(v)
            if ru != rv:
                parent[ru] = rv
                components -= 1
                if components <= k:
                    return w
        return 0


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        (5, [[0, 1, 4], [1, 2, 3], [1, 3, 2], [3, 4, 6]], 2, 4),
        (4, [[0, 1, 5], [1, 2, 5], [2, 3, 5]], 1, 5),
        (4, [[0, 1, 5], [1, 2, 5], [2, 3, 5]], 4, 0),
    ]
    for idx, (n, edges, k, expected) in enumerate(test_cases):
        result = solution.minCost(n, [e[:] for e in edges], k)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
