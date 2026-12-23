"""1782. 统计点对的数目"""

from collections import Counter


class Solution:
    def countPairs(
        self, n: int, edges: list[list[int]], queries: list[int]
    ) -> list[int]:
        deg = [0] * (n + 1)
        shared: Counter[tuple[int, int]] = Counter()
        for u, v in edges:
            if u > v:
                u, v = v, u
            deg[u] += 1
            deg[v] += 1
            shared[(u, v)] += 1

        sorted_deg = sorted(deg[1:])
        ans: list[int] = []
        for q in queries:
            total = 0
            left, right = 0, n - 1
            while left < right:
                if sorted_deg[left] + sorted_deg[right] > q:
                    total += right - left
                    right -= 1
                else:
                    left += 1
            for (u, v), c in shared.items():
                if deg[u] + deg[v] > q and deg[u] + deg[v] - c <= q:
                    total -= 1
            ans.append(total)
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (4, [[1, 2], [2, 4], [1, 3], [2, 3], [2, 1]], [2, 3], [6, 5]),
        (
            5,
            [[1, 5], [1, 5], [3, 4], [2, 5], [1, 3], [5, 1], [2, 3], [2, 5]],
            [1, 2, 3, 4, 5],
            [10, 10, 9, 8, 6],
        ),
    ]
    for i, (n, edges, queries, expected) in enumerate(test_cases):
        result = sol.countPairs(n, edges, queries)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
