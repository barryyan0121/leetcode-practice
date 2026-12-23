"""2225. 找出输掉零场或一场比赛的玩家"""


class Solution:
    def findWinners(self, matches: list[list[int]]) -> list[list[int]]:
        losses: dict[int, int] = {}
        for w, l in matches:
            losses.setdefault(w, 0)
            losses[l] = losses.get(l, 0) + 1
        zero = sorted(p for p, c in losses.items() if c == 0)
        one = sorted(p for p, c in losses.items() if c == 1)
        return [zero, one]


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (
            [
                [1, 3],
                [2, 3],
                [3, 6],
                [5, 6],
                [5, 7],
                [4, 5],
                [4, 8],
                [4, 9],
                [10, 4],
                [10, 9],
            ],
            [[1, 2, 10], [4, 5, 7, 8]],
        ),
        ([[2, 3], [1, 3], [5, 4], [6, 4]], [[1, 2, 5, 6], []]),
    ]
    for i, (matches, expected) in enumerate(test_cases):
        result = sol.findWinners(matches)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
