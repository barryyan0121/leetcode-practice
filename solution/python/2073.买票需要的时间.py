"""2073. 买票需要的时间"""


class Solution:
    def timeRequiredToBuy(self, tickets: list[int], k: int) -> int:
        target = tickets[k]
        return sum(
            min(t, target if i <= k else target - 1) for i, t in enumerate(tickets)
        )


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([2, 3, 2], 2, 6),
        ([5, 1, 1, 1], 0, 8),
    ]
    for i, (tickets, k, expected) in enumerate(test_cases):
        result = sol.timeRequiredToBuy(tickets, k)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
