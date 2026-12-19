"""1599. 经营摩天轮的最大利润"""


class Solution:
    def minOperationsMaxProfit(
        self, customers: list[int], boardingCost: int, runningCost: int
    ) -> int:
        waiting = 0
        profit = 0
        max_profit = 0
        best_rot = -1
        rot = 0
        i = 0
        n = len(customers)

        while i < n or waiting > 0:
            if i < n:
                waiting += customers[i]
                i += 1
            board = min(4, waiting)
            waiting -= board
            rot += 1
            profit += board * boardingCost - runningCost
            if profit > max_profit:
                max_profit = profit
                best_rot = rot

        return best_rot


if __name__ == "__main__":
    test_cases = [
        (([8, 3], 5, 6), 3),
        (([10, 9, 6], 6, 4), 7),
        (([3, 4, 0, 5, 1], 1, 92), -1),
    ]
    for _, (args, expected) in enumerate(test_cases):
        assert Solution().minOperationsMaxProfit(*args) == expected
