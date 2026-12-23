"""2952. 需要添加的硬币的最小数量"""


class Solution:
    def minimumAddedCoins(self, coins: list[int], target: int) -> int:
        coins.sort()
        ans = 0
        reach = 0
        i = 0
        while reach < target:
            if i < len(coins) and coins[i] <= reach + 1:
                reach += coins[i]
                i += 1
            else:
                reach += reach + 1
                ans += 1
        return ans


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([1, 4, 10], 19, 2),
        ([1, 4, 10, 5, 7, 19], 19, 1),
        ([1, 1, 1], 20, 3),
    ]
    for idx, (coins, target, expected) in enumerate(test_cases):
        result = solution.minimumAddedCoins(coins[:], target)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
