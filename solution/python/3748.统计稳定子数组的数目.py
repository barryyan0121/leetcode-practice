"""3748. 统计稳定子数组的数目"""


class Solution:
    def countStableSubarrays(
        self, nums: list[int], queries: list[list[int]]
    ) -> list[int]:
        n = len(nums)
        left_start = [0] * n
        for i in range(1, n):
            left_start[i] = left_start[i - 1] if nums[i] >= nums[i - 1] else i

        right_end = [n - 1] * n
        for i in range(n - 2, -1, -1):
            right_end[i] = right_end[i + 1] if nums[i] <= nums[i + 1] else i

        pref = [0] * (n + 1)
        for i in range(n):
            pref[i + 1] = pref[i] + (i - left_start[i] + 1)

        ans = []
        for l, r in queries:
            end_of_first = right_end[l]
            if end_of_first >= r:
                m = r - l + 1
                ans.append(m * (m + 1) // 2)
            else:
                m = end_of_first - l + 1
                ans.append(m * (m + 1) // 2 + pref[r + 1] - pref[end_of_first + 1])
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([3, 1, 2], [[0, 1], [1, 2], [0, 2]], [2, 3, 4]),
        ([2, 2], [[0, 1], [0, 0]], [3, 1]),
    ]
    for i, (nums, queries, expected) in enumerate(test_cases):
        result = sol.countStableSubarrays(nums, queries)
        assert result == expected, f"Case {i} failed: expected {expected}, got {result}"
    print(f"All {len(test_cases)} test cases passed!")
