"""2867. 统计树中的合法路径数目"""


class Solution:
    def countPaths(self, n: int, edges: list[list[int]]) -> int:
        is_prime = [True] * (n + 1)
        is_prime[0] = False
        if n >= 1:
            is_prime[1] = False
        for i in range(2, int(n**0.5) + 1):
            if is_prime[i]:
                for j in range(i * i, n + 1, i):
                    is_prime[j] = False

        parent = list(range(n + 1))
        size = [1] * (n + 1)

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(a: int, b: int) -> None:
            ra, rb = find(a), find(b)
            if ra != rb:
                if size[ra] < size[rb]:
                    ra, rb = rb, ra
                parent[rb] = ra
                size[ra] += size[rb]

        g: list[list[int]] = [[] for _ in range(n + 1)]
        for u, v in edges:
            g[u].append(v)
            g[v].append(u)
            if not is_prime[u] and not is_prime[v]:
                union(u, v)

        ans = 0
        for p in range(2, n + 1):
            if not is_prime[p]:
                continue
            total = 0
            for v in g[p]:
                if not is_prime[v]:
                    sz = size[find(v)]
                    ans += sz * (total + 1)
                    total += sz
        return ans


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        (5, [[1, 2], [1, 3], [2, 4], [2, 5]], 4),
        (6, [[1, 2], [1, 3], [2, 4], [3, 5], [3, 6]], 6),
    ]
    for idx, (n, edges, expected) in enumerate(test_cases):
        result = solution.countPaths(n, edges)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
