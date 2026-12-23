"""1819. 序列中不同最大公约数的数目"""

from math import gcd


class Solution:
    def countDifferentSubsequenceGCDs(self, nums: list[int]) -> int:
        max_val = max(nums)
        present = [False] * (max_val + 1)
        for x in nums:
            present[x] = True

        ans = 0
        for g in range(1, max_val + 1):
            cur = 0
            for mult in range(g, max_val + 1, g):
                if present[mult]:
                    cur = gcd(cur, mult)
                    if cur == g:
                        ans += 1
                        break
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([6, 10, 3], 5),
        ([5, 15, 40, 5, 6], 7),
    ]
    for i, (nums, expected) in enumerate(test_cases):
        result = sol.countDifferentSubsequenceGCDs(nums)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
