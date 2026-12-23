"""3413. 收集连续 K 个袋子可以获得的最多硬币数量"""


class Solution:
    def maximumCoins(self, coins: list[list[int]], k: int) -> int:
        coins.sort()

        def solve(segs: list[list[int]]) -> int:
            ans = 0
            cover = 0
            left = 0
            for l, r, c in segs:
                cover += (r - l + 1) * c
                while segs[left][1] < r - k + 1:
                    cover -= (segs[left][1] - segs[left][0] + 1) * segs[left][2]
                    left += 1
                uncover = max(0, (r - k + 1 - segs[left][0]) * segs[left][2])
                ans = max(ans, cover - uncover)
            return ans

        ans1 = solve(coins)
        rev = [[-r, -l, c] for l, r, c in reversed(coins)]
        ans2 = solve(rev)
        return max(ans1, ans2)


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([[8, 10, 1], [1, 3, 2], [5, 6, 4]], 4, 10),
        ([[1, 10, 3]], 2, 6),
    ]
    for idx, (coins, k, expected) in enumerate(test_cases):
        result = solution.maximumCoins([c[:] for c in coins], k)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
