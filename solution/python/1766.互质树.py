"""1766. 互质树"""

from math import gcd
import sys

sys.setrecursionlimit(200000)


class Solution:
    def getCoprimes(self, nums: list[int], edges: list[list[int]]) -> list[int]:
        n = len(nums)
        adj: list[list[int]] = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        coprimes = [[j for j in range(1, 51) if gcd(i, j) == 1] for i in range(51)]
        ans = [-1] * n
        # last[v] = (depth, node) for value v on current root-to-node path
        last: list[tuple[int, int]] = [(-1, -1)] * 51

        def dfs(u: int, parent: int, depth: int) -> None:
            val = nums[u]
            best_d, best_node = -1, -1
            for c in coprimes[val]:
                d, node = last[c]
                if d > best_d:
                    best_d, best_node = d, node
            ans[u] = best_node

            prev = last[val]
            last[val] = (depth, u)
            for v in adj[u]:
                if v != parent:
                    dfs(v, u, depth + 1)
            last[val] = prev

        dfs(0, -1, 0)
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([2, 3, 3, 2], [[0, 1], [1, 2], [1, 3]], [-1, 0, 0, 1]),
        (
            [5, 6, 10, 2, 3, 6, 15],
            [[0, 1], [0, 2], [1, 3], [1, 4], [2, 5], [2, 6]],
            [-1, 0, -1, 0, 0, 0, -1],
        ),
    ]
    for i, (nums, edges, expected) in enumerate(test_cases):
        result = sol.getCoprimes(nums, edges)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
