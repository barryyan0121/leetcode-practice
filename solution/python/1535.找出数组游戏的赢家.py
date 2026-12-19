"""1535. 找出数组游戏的赢家"""


class Solution:
    def getWinner(self, arr: list[int], k: int) -> int:
        winner = arr[0]
        streak = 0
        for num in arr[1:]:
            if winner > num:
                streak += 1
            else:
                winner = num
                streak = 1
            if streak == k:
                return winner
        return winner


if __name__ == "__main__":
    test_cases = [
        (([2, 1, 3, 5, 4, 6, 7], 2), 5),
        (([3, 2, 1], 10), 3),
    ]
    for _, (args, expected) in enumerate(test_cases):
        assert Solution().getWinner(*args) == expected
