"""2316. 统计无向图中无法互相到达点对数"""


class Solution:
    def countPairs(self, n: int, edges: list[list[int]]) -> int:
        parent = list(range(n))
        size = [1] * n

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for u, v in edges:
            ru, rv = find(u), find(v)
            if ru != rv:
                if size[ru] < size[rv]:
                    ru, rv = rv, ru
                parent[rv] = ru
                size[ru] += size[rv]

        total = 0
        for i in range(n):
            if parent[i] == i:
                total += size[i] * (n - size[i])
        return total // 2


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (3, [[0, 1], [0, 2], [1, 2]], 0),
        (7, [[0, 2], [0, 5], [2, 4], [1, 6], [5, 4]], 14),
    ]
    for i, (n, edges, expected) in enumerate(test_cases):
        result = sol.countPairs(n, edges)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
