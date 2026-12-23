"""3685. 含上限元素的子序列和"""


class Solution:
    def subsequenceSumAfterCapping(self, nums: list[int], k: int) -> list[bool]:
        n = len(nums)
        nums.sort()
        mask = (1 << (k + 1)) - 1
        dp = 1
        idx = 0
        ans = [False] * n

        for x in range(1, n + 1):
            while idx < n and nums[idx] < x:
                dp = (dp | (dp << nums[idx])) & mask
                idx += 1
            capped_cnt = n - idx
            max_take = min(capped_cnt, k // x)
            for t in range(max_take + 1):
                if (dp >> (k - t * x)) & 1:
                    ans[x - 1] = True
                    break

        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([4, 3, 2, 4], 5, [False, False, True, True]),
        ([1, 2, 3, 4, 5], 3, [True, True, True, True, True]),
    ]
    for i, (nums, k, expected) in enumerate(test_cases):
        result = sol.subsequenceSumAfterCapping(nums, k)
        assert result == expected, f"Case {i} failed: expected {expected}, got {result}"
    print(f"All {len(test_cases)} test cases passed!")
