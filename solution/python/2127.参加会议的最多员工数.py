"""2127. 参加会议的最多员工数"""

from collections import deque


class Solution:
    def maximumInvitations(self, favorite: list[int]) -> int:
        n = len(favorite)
        indeg = [0] * n
        for f in favorite:
            indeg[f] += 1

        q: deque[int] = deque(i for i in range(n) if indeg[i] == 0)
        chain = [0] * n
        while q:
            u = q.popleft()
            v = favorite[u]
            if chain[u] + 1 > chain[v]:
                chain[v] = chain[u] + 1
            indeg[v] -= 1
            if indeg[v] == 0:
                q.append(v)

        max_cycle = 0
        sum_two_cycles = 0
        for i in range(n):
            if indeg[i] == 0:
                continue
            cycle_len = 0
            cur = i
            while indeg[cur] > 0:
                indeg[cur] = 0
                cur = favorite[cur]
                cycle_len += 1
            if cycle_len == 2:
                sum_two_cycles += 2 + chain[i] + chain[favorite[i]]
            elif cycle_len > max_cycle:
                max_cycle = cycle_len
        return max(max_cycle, sum_two_cycles)


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([2, 2, 1, 2], 3),
        ([1, 2, 0], 3),
        ([3, 0, 1, 4, 1], 4),
    ]
    for i, (favorite, expected) in enumerate(test_cases):
        result = sol.maximumInvitations(favorite)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
