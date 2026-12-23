"""3681. 子序列最大XOR值"""


class Solution:
    def maxXorSubsequences(self, nums: list[int]) -> int:
        basis: list[int] = []
        for x in nums:
            for b in basis:
                if (x ^ b) < x:
                    x ^= b
            if x:
                basis.append(x)
                basis.sort(reverse=True)

        ans = 0
        for b in basis:
            if (ans ^ b) > ans:
                ans ^= b
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([1, 2, 3], 3),
        ([5, 2], 7),
        ([0, 0], 0),
    ]
    for i, (nums, expected) in enumerate(test_cases):
        result = sol.maxXorSubsequences(nums)
        assert result == expected, f"Case {i} failed: expected {expected}, got {result}"
    print(f"All {len(test_cases)} test cases passed!")
