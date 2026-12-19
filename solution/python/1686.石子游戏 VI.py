"""1686. 石子游戏 VI"""


class Solution:
    def stoneGameVI(self, aliceValues: list[int], bobValues: list[int]) -> int:
        pairs = sorted(
            zip(aliceValues, bobValues),
            key=lambda p: p[0] + p[1],
            reverse=True,
        )
        alice = sum(p[0] for p in pairs[0::2])
        bob = sum(p[1] for p in pairs[1::2])
        if alice > bob:
            return 1
        if alice < bob:
            return -1
        return 0


if __name__ == "__main__":
    test_cases = [
        (([1, 3], [2, 1]), 1),
        (([1, 2], [3, 1]), 0),
        (([2, 4, 3], [1, 6, 7]), -1),
    ]
    for _, (args, expected) in enumerate(test_cases):
        assert Solution().stoneGameVI(*args) == expected
