"""1815. 得到新鲜甜甜圈的最多组数"""

from functools import lru_cache


class Solution:
    def maxHappyGroups(self, batchSize: int, groups: list[int]) -> int:
        cnt = [0] * batchSize
        for g in groups:
            cnt[g % batchSize] += 1

        ans = cnt[0]
        cnt[0] = 0
        for r in range(1, (batchSize + 1) // 2):
            pairs = min(cnt[r], cnt[batchSize - r])
            ans += pairs
            cnt[r] -= pairs
            cnt[batchSize - r] -= pairs
        if batchSize % 2 == 0:
            half = batchSize // 2
            pairs = cnt[half] // 2
            ans += pairs
            cnt[half] -= pairs * 2

        @lru_cache(maxsize=None)
        def dfs(rem: int, state: tuple[int, ...]) -> int:
            best = 0
            for r in range(1, batchSize):
                if state[r] > 0:
                    nxt = state[:r] + (state[r] - 1,) + state[r + 1 :]
                    val = dfs((rem + r) % batchSize, nxt) + (1 if rem == 0 else 0)
                    if val > best:
                        best = val
            return best

        return ans + dfs(0, tuple(cnt))


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (3, [1, 2, 3, 4, 5, 6], 4),
        (4, [1, 3, 2, 5, 2, 2, 1, 6], 4),
    ]
    for i, (batch_size, groups, expected) in enumerate(test_cases):
        result = sol.maxHappyGroups(batch_size, groups)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
