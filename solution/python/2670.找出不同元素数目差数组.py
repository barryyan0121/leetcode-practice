"""2670. 找出不同元素数目差数组"""


class Solution:
    def distinctDifferenceArray(self, nums: list[int]) -> list[int]:
        n = len(nums)
        suf = [0] * (n + 1)
        seen: set[int] = set()
        for i in range(n - 1, -1, -1):
            seen.add(nums[i])
            suf[i] = len(seen)
        seen.clear()
        ans: list[int] = []
        for i, x in enumerate(nums):
            seen.add(x)
            ans.append(len(seen) - suf[i + 1])
        return ans


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([1, 2, 3, 4, 5], [-3, -1, 1, 3, 5]),
        ([3, 2, 3, 4, 2], [-2, -1, 0, 2, 3]),
    ]
    for idx, (nums, expected) in enumerate(test_cases):
        result = solution.distinctDifferenceArray(nums)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
