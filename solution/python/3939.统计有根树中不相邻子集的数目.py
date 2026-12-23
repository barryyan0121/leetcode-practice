"""3939. 统计有根树中不相邻子集的数目"""

from typing import List


class Solution:
    def countValidSubsets(self, parent: List[int], nums: List[int], k: int) -> int:
        mod = 10**9 + 7
        n = len(parent)
        dp0 = [[0] * k for _ in range(n)]
        dp1 = [[0] * k for _ in range(n)]
        for i in range(n):
            dp0[i][0] = 1
            dp1[i][nums[i] % k] = 1

        def convolve(a: list[int], b: list[int]) -> list[int]:
            res = [0] * k
            for r1, v1 in enumerate(a):
                if v1 == 0:
                    continue
                for r2, v2 in enumerate(b):
                    if v2 == 0:
                        continue
                    nr = r1 + r2
                    if nr >= k:
                        nr -= k
                    res[nr] = (res[nr] + v1 * v2) % mod
            return res

        for u in range(n - 1, 0, -1):
            p = parent[u]
            comb = [(dp0[u][r] + dp1[u][r]) % mod for r in range(k)]
            dp0[p] = convolve(dp0[p], comb)
            dp1[p] = convolve(dp1[p], dp0[u])

        return (dp0[0][0] + dp1[0][0] - 1) % mod


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([-1, 0, 1], [1, 2, 3], 3, 1),
        ([-1, 0, 0, 0], [2, 1, 2, 1], 3, 2),
        ([-1], [6], 3, 1),
    ]
    for idx, (parent, nums, k, expected) in enumerate(test_cases):
        result = sol.countValidSubsets(parent, nums, k)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
