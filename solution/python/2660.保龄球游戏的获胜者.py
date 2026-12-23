"""2660. 保龄球游戏的获胜者"""


class Solution:
    def isWinner(self, player1: list[int], player2: list[int]) -> int:
        def score(pins: list[int]) -> int:
            total = 0
            for i, p in enumerate(pins):
                double = (i >= 1 and pins[i - 1] == 10) or (
                    i >= 2 and pins[i - 2] == 10
                )
                total += p * 2 if double else p
            return total

        s1, s2 = score(player1), score(player2)
        if s1 > s2:
            return 1
        if s2 > s1:
            return 2
        return 0


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([4, 10, 7, 9], [6, 5, 2, 3], 1),
        ([3, 5, 7, 6], [8, 10, 10, 2], 2),
        ([2, 3], [4, 1], 0),
    ]
    for idx, (p1, p2, expected) in enumerate(test_cases):
        result = solution.isWinner(p1, p2)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
