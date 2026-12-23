"""1697. 检查边长度限制的路径是否存在"""


class Solution:
    def distanceLimitedPathsExist(
        self, n: int, edgeList: list[list[int]], queries: list[list[int]]
    ) -> list[bool]:
        parent = list(range(n))

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(a: int, b: int) -> None:
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[ra] = rb

        edgeList.sort(key=lambda e: e[2])
        indexed_queries = sorted(enumerate(queries), key=lambda q: q[1][2])
        ans = [False] * len(queries)
        e_idx = 0
        m = len(edgeList)

        for q_idx, (u, v, limit) in indexed_queries:
            while e_idx < m and edgeList[e_idx][2] < limit:
                union(edgeList[e_idx][0], edgeList[e_idx][1])
                e_idx += 1
            ans[q_idx] = find(u) == find(v)
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (
            3,
            [[0, 1, 2], [1, 2, 4], [2, 0, 8], [1, 0, 16]],
            [[0, 1, 2], [0, 2, 5]],
            [False, True],
        ),
        (
            5,
            [[0, 1, 10], [1, 2, 5], [2, 3, 9], [3, 4, 13]],
            [[0, 4, 14], [1, 4, 13]],
            [True, False],
        ),
    ]
    for i, (n, edge_list, queries, expected) in enumerate(test_cases):
        result = sol.distanceLimitedPathsExist(n, [e[:] for e in edge_list], queries)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
