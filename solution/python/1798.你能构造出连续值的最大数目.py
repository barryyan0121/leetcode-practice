"""1798. 你能构造出连续值的最大数目"""


class Solution:
    def getMaximumConsecutive(self, coins: list[int]) -> int:
        coins.sort()
        reach = 1
        for c in coins:
            if c > reach:
                break
            reach += c
        return reach


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([1, 3], 2),
        ([1, 1, 1, 4], 8),
        ([1, 4, 10, 3, 1], 20),
    ]
    for i, (coins, expected) in enumerate(test_cases):
        result = sol.getMaximumConsecutive(coins[:])
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
