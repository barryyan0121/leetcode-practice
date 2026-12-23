"""2342. 数位和相等数对的最大和"""


class Solution:
    def maximumSum(self, nums: list[int]) -> int:
        best_for_sum: dict[int, int] = {}
        ans = -1
        for x in nums:
            s = 0
            t = x
            while t:
                s += t % 10
                t //= 10
            if s in best_for_sum:
                if best_for_sum[s] + x > ans:
                    ans = best_for_sum[s] + x
                if x > best_for_sum[s]:
                    best_for_sum[s] = x
            else:
                best_for_sum[s] = x
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([18, 43, 36, 13, 7], 54),
        ([10, 12, 19, 14], -1),
    ]
    for i, (nums, expected) in enumerate(test_cases):
        result = sol.maximumSum(nums)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
