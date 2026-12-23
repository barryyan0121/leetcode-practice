"""3952. 下标覆盖处的最大总和"""

from typing import List


class Solution:
    def maxTotal(self, nums: List[int], s: str) -> int:
        n = len(nums)
        ans = 0
        i = 0
        while i < n:
            if s[i] == "0":
                i += 1
                continue
            j = i
            total = 0
            min_val = 10**18
            if i > 0:
                total += nums[i - 1]
                min_val = nums[i - 1]
            while j < n and s[j] == "1":
                total += nums[j]
                if nums[j] < min_val:
                    min_val = nums[j]
                j += 1
            if i == 0:
                ans += total
            else:
                ans += total - min_val
            i = j
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([9, 2, 6, 1], "0101", 15),
        ([5, 1, 4], "001", 4),
        ([9, 3, 5], "011", 14),
        ([4, 5, 6], "111", 15),
    ]
    for idx, (nums, s, expected) in enumerate(test_cases):
        result = sol.maxTotal(nums, s)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
