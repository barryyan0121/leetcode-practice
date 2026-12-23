"""3766. 将数字变成二进制回文数的最少操作"""

from bisect import bisect_left


class Solution:
    def minOperations(self, nums: list[int]) -> list[int]:
        limit = max(nums) * 2 + 2
        pals = [x for x in range(1, limit) if (b := bin(x)[2:]) == b[::-1]]

        ans = []
        for x in nums:
            idx = bisect_left(pals, x)
            best = abs(pals[idx] - x)
            if idx > 0:
                best = min(best, abs(x - pals[idx - 1]))
            ans.append(best)
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([1, 2, 4], [0, 1, 1]),
        ([6, 7, 12], [1, 0, 3]),
        ([5, 9, 15], [0, 0, 0]),
    ]
    for idx, (nums, expected) in enumerate(test_cases):
        result = sol.minOperations(nums)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
