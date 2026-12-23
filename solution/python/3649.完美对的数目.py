"""3649. 完美对的数目"""


class Solution:
    def perfectPairs(self, nums: list[int]) -> int:
        # Condition simplifies to: max(|a|, |b|) <= 2 * min(|a|, |b|)
        arr = sorted(abs(x) for x in nums)
        ans = 0
        right = 0
        n = len(arr)
        for left in range(n):
            while right < n and arr[right] <= 2 * arr[left]:
                right += 1
            ans += right - left - 1
        return ans


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([0, 1, 2, 3], 2),
        ([-3, 2, -1, 4], 4),
        ([1, 10, 100, 1000], 0),
    ]
    for idx, (nums, expected) in enumerate(test_cases):
        result = solution.perfectPairs(nums)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
