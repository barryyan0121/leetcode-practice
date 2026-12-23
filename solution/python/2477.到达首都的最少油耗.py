"""2477. 到达首都的最少油耗"""

import sys

sys.setrecursionlimit(200000)


class Solution:
    def minimumFuelCost(self, roads: list[list[int]], seats: int) -> int:
        n = len(roads) + 1
        adj: list[list[int]] = [[] for _ in range(n)]
        for u, v in roads:
            adj[u].append(v)
            adj[v].append(u)

        fuel = 0

        def dfs(u: int, parent: int) -> int:
            nonlocal fuel
            size = 1
            for v in adj[u]:
                if v != parent:
                    size += dfs(v, u)
            if u != 0:
                fuel += (size + seats - 1) // seats
            return size

        dfs(0, -1)
        return fuel


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([[0, 1], [0, 2], [0, 3]], 5, 3),
        ([[3, 1], [3, 2], [1, 0], [0, 4], [0, 5], [4, 6]], 2, 7),
        ([], 1, 0),
    ]
    for i, (roads, seats, expected) in enumerate(test_cases):
        result = sol.minimumFuelCost(roads, seats)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
