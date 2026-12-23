"""2454. 下一个更大元素 IV"""


class Solution:
    def secondGreaterElement(self, nums: list[int]) -> list[int]:
        n = len(nums)
        ans = [-1] * n
        s1: list[int] = []
        s2: list[int] = []
        for i, x in enumerate(nums):
            while s2 and nums[s2[-1]] < x:
                ans[s2.pop()] = x
            tmp: list[int] = []
            while s1 and nums[s1[-1]] < x:
                tmp.append(s1.pop())
            s2.extend(reversed(tmp))
            s1.append(i)
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([2, 4, 0, 9, 6], [9, 6, 6, -1, -1]),
        ([3, 3], [-1, -1]),
    ]
    for i, (nums, expected) in enumerate(test_cases):
        result = sol.secondGreaterElement(nums)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
