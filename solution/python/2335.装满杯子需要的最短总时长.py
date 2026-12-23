"""2335. 装满杯子需要的最短总时长"""


class Solution:
    def fillCups(self, amount: list[int]) -> int:
        return max(max(amount), (sum(amount) + 1) // 2)


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([1, 4, 2], 4),
        ([5, 4, 4], 7),
        ([5, 0, 0], 5),
    ]
    for i, (amount, expected) in enumerate(test_cases):
        result = sol.fillCups(amount)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
