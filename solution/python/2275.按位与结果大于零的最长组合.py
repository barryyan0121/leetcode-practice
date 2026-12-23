"""2275. 按位与结果大于零的最长组合"""


class Solution:
    def largestCombination(self, candidates: list[int]) -> int:
        return max(sum((x >> b) & 1 for x in candidates) for b in range(24))


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([16, 17, 71, 62, 12, 24, 14], 4),
        ([8, 8], 2),
    ]
    for i, (candidates, expected) in enumerate(test_cases):
        result = sol.largestCombination(candidates)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
