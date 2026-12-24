"""3969. 求和后首尾数字相同的有效子数组 I"""


class Solution:
    def countValidSubarrays(self, nums: list[int], x: int) -> int:
        n = len(nums)
        sx = str(x)
        ans = 0
        for i in range(n):
            s = 0
            for j in range(i, n):
                s += nums[j]
                if s % 10 == x and str(s)[0] == sx:
                    ans += 1
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([1, 100, 1], 1, 4),
        ([1], 2, 0),
    ]
    for idx, (nums, x, expected) in enumerate(test_cases):
        result = sol.countValidSubarrays(nums, x)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
