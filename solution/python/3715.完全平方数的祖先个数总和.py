"""3715. 完全平方数的祖先个数总和"""

from collections import defaultdict


class Solution:
    def sumOfAncestors(
        self, n: int, edges: list[list[int]], nums: list[int]
    ) -> int:
        mx = max(nums)
        spf = list(range(mx + 1))
        for i in range(2, int(mx**0.5) + 1):
            if spf[i] == i:
                for j in range(i * i, mx + 1, i):
                    if spf[j] == j:
                        spf[j] = i

        def square_free(x: int) -> int:
            res = 1
            while x > 1:
                p = spf[x]
                odd = 0
                while x % p == 0:
                    x //= p
                    odd ^= 1
                if odd:
                    res *= p
            return res

        sf = [square_free(x) for x in nums]
        adj: list[list[int]] = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        ans = 0
        cnt: dict[int, int] = defaultdict(int)
        # Iterative DFS to avoid recursion limit on n = 10^5
        stack: list[tuple[int, int, int]] = [(0, -1, 0)]
        while stack:
            u, parent, state = stack.pop()
            key = sf[u]
            if state == 0:
                if u != 0:
                    ans += cnt[key]
                cnt[key] += 1
                stack.append((u, parent, 1))
                for v in adj[u]:
                    if v != parent:
                        stack.append((v, u, 0))
            else:
                cnt[key] -= 1

        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (3, [[0, 1], [1, 2]], [2, 8, 2], 3),
        (3, [[0, 1], [0, 2]], [1, 2, 4], 1),
        (4, [[0, 1], [0, 2], [1, 3]], [1, 2, 9, 4], 2),
    ]
    for i, (n, edges, nums, expected) in enumerate(test_cases):
        result = sol.sumOfAncestors(n, edges, nums)
        assert result == expected, f"Case {i} failed: expected {expected}, got {result}"
    print(f"All {len(test_cases)} test cases passed!")
