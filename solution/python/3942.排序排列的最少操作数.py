"""3942. 排序排列的最少操作数"""

from typing import List


class Solution:
    def minOperations(self, nums: List[int]) -> int:
        n = len(nums)
        if n == 1:
            return 0
        pos = nums.index(0)
        ans = 10**18

        if all(nums[(pos + i) % n] == i for i in range(n)):
            ans = min(ans, pos, 2 + n - pos)

        if all(nums[(pos - i) % n] == i for i in range(n)):
            ans = min(ans, n - pos, 1 + (pos + 1) % n)

        return -1 if ans == 10**18 else ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([0, 2, 1], 2),
        ([1, 0, 2], 2),
        ([2, 0, 1, 3], -1),
        ([0, 1, 2], 0),
        ([1, 0], 1),
    ]
    for idx, (nums, expected) in enumerate(test_cases):
        result = sol.minOperations(nums)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
