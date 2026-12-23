"""2908. 元素和最小的山形三元组 I"""


class Solution:
    def minimumSum(self, nums: list[int]) -> int:
        n = len(nums)
        suf = [0] * n
        suf[-1] = nums[-1]
        for i in range(n - 2, -1, -1):
            suf[i] = min(suf[i + 1], nums[i])
        pre = nums[0]
        ans = float("inf")
        for j in range(1, n - 1):
            if pre < nums[j] and suf[j + 1] < nums[j]:
                ans = min(ans, pre + nums[j] + suf[j + 1])
            pre = min(pre, nums[j])
        return -1 if ans == float("inf") else int(ans)


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([8, 6, 1, 5, 3], 9),
        ([5, 4, 8, 7, 10, 2], 13),
        ([6, 5, 4, 3, 4, 5], -1),
    ]
    for idx, (nums, expected) in enumerate(test_cases):
        result = solution.minimumSum(nums)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
