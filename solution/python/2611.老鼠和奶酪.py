"""2611. 老鼠和奶酪"""


class Solution:
    def miceAndCheese(self, reward1: list[int], reward2: list[int], k: int) -> int:
        diffs = sorted((a - b for a, b in zip(reward1, reward2)), reverse=True)
        return sum(reward2) + sum(diffs[:k])


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([1, 1, 3, 4], [4, 4, 1, 1], 2, 15),
        ([1, 1], [1, 1], 2, 2),
    ]
    for idx, (reward1, reward2, k, expected) in enumerate(test_cases):
        result = solution.miceAndCheese(reward1, reward2, k)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
