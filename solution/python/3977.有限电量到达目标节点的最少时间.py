"""3977. 有限电量到达目标节点的最少时间"""

import heapq
from typing import List


class Solution:
    def minTimeMaxPower(
        self,
        n: int,
        edges: List[List[int]],
        power: int,
        cost: List[int],
        source: int,
        target: int,
    ) -> List[int]:
        adj: list[list[tuple[int, int]]] = [[] for _ in range(n)]
        for u, v, t in edges:
            adj[u].append((v, t))

        best_power = [-1] * n
        heap: list[tuple[int, int, int]] = [(0, -power, source)]
        while heap:
            time, neg_rem, u = heapq.heappop(heap)
            rem = -neg_rem
            if rem <= best_power[u]:
                continue
            best_power[u] = rem
            if u == target:
                return [time, rem]
            if rem >= cost[u]:
                nrem = rem - cost[u]
                for v, t in adj[u]:
                    if nrem > best_power[v]:
                        heapq.heappush(heap, (time + t, -nrem, v))
        return [-1, -1]


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (
            5,
            [[0, 1, 1], [1, 4, 1], [0, 2, 1], [2, 3, 1], [3, 4, 1]],
            4,
            [2, 3, 1, 1, 1],
            0,
            4,
            [3, 0],
        ),
        (3, [[0, 1, 2], [1, 2, 2], [2, 0, 2]], 3, [1, 1, 1], 1, 1, [0, 3]),
        (4, [[0, 1, 3], [2, 3, 4]], 3, [1, 1, 1, 1], 0, 3, [-1, -1]),
    ]
    for idx, (n, edges, power, cost, src, dst, expected) in enumerate(test_cases):
        result = sol.minTimeMaxPower(n, edges, power, cost, src, dst)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
