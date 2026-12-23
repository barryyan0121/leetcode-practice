"""2731. 移动机器人"""


class Solution:
    def sumDistance(self, nums: list[int], s: str, d: int) -> int:
        mod = 10**9 + 7
        pos = sorted(x + d if c == "R" else x - d for x, c in zip(nums, s))
        ans = 0
        prefix = 0
        for i, p in enumerate(pos):
            ans = (ans + i * p - prefix) % mod
            prefix += p
        return ans


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([-2, 0, 2], "RLL", 3, 8),
        ([1, 0], "RL", 2, 5),
    ]
    for idx, (nums, s, d, expected) in enumerate(test_cases):
        result = solution.sumDistance(nums, s, d)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
