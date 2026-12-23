"""1764. 通过连接另一个数组的子数组得到一个数组"""


class Solution:
    def canChoose(self, groups: list[list[int]], nums: list[int]) -> bool:
        idx = 0
        n = len(nums)
        for g in groups:
            m = len(g)
            found = False
            while idx + m <= n:
                if nums[idx : idx + m] == g:
                    idx += m
                    found = True
                    break
                idx += 1
            if not found:
                return False
        return True


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([[1, -1, -1], [3, -2, 0]], [1, -1, 0, 1, -1, -1, 3, -2, 0], True),
        ([[10, -2], [1, 2, 3, 4]], [1, 2, 3, 4, 10, -2], False),
        ([[1, 2, 3], [3, 4]], [7, 7, 1, 2, 3, 4, 7, 7], False),
    ]
    for i, (groups, nums, expected) in enumerate(test_cases):
        result = sol.canChoose(groups, nums)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
