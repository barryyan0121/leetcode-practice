"""2347. 最好的扑克手牌"""

from collections import Counter


class Solution:
    def bestHand(self, ranks: list[int], suits: list[str]) -> str:
        if len(set(suits)) == 1:
            return "Flush"
        max_cnt = max(Counter(ranks).values())
        if max_cnt >= 3:
            return "Three of a Kind"
        if max_cnt == 2:
            return "Pair"
        return "High Card"


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([13, 2, 3, 1, 9], ["a", "a", "a", "a", "a"], "Flush"),
        ([4, 4, 2, 4, 4], ["d", "a", "a", "b", "c"], "Three of a Kind"),
        ([10, 10, 2, 12, 9], ["a", "b", "c", "a", "d"], "Pair"),
    ]
    for i, (ranks, suits, expected) in enumerate(test_cases):
        result = sol.bestHand(ranks, suits)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
