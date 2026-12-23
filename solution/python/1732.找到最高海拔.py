"""1732. 找到最高海拔"""


class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        cur = 0
        ans = 0
        for g in gain:
            cur += g
            if cur > ans:
                ans = cur
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([-5, 1, 5, 0, -7], 1),
        ([-4, -3, -2, -1, 4, 3, 2], 0),
    ]
    for i, (gain, expected) in enumerate(test_cases):
        result = sol.largestAltitude(gain)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
