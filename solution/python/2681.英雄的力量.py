"""2681. 英雄的力量"""


class Solution:
    def sumOfPower(self, nums: list[int]) -> int:
        mod = 10**9 + 7
        nums.sort()
        ans = 0
        s = 0
        for x in nums:
            ans = (ans + x * x * (x + s)) % mod
            s = (s * 2 + x) % mod
        return ans


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([2, 1, 4], 141),
        ([1, 1, 1], 7),
    ]
    for idx, (nums, expected) in enumerate(test_cases):
        result = solution.sumOfPower(nums[:])
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
