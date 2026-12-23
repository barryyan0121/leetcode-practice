"""3780. 能被3整除的三元组最大和"""


class Solution:
    def maximumSum(self, nums: list[int]) -> int:
        groups: list[list[int]] = [[], [], []]
        for x in nums:
            groups[x % 3].append(x)
        for g in groups:
            g.sort(reverse=True)

        ans = 0
        for g in groups:
            if len(g) >= 3:
                ans = max(ans, g[0] + g[1] + g[2])
        if groups[0] and groups[1] and groups[2]:
            ans = max(ans, groups[0][0] + groups[1][0] + groups[2][0])
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([4, 2, 3, 1], 9),
        ([2, 1, 5], 0),
        ([3, 6, 9, 1, 2], 18),
    ]
    for idx, (nums, expected) in enumerate(test_cases):
        result = sol.maximumSum(nums)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
