"""1703. 得到连续 K 个 1 的最少相邻交换次数"""


class Solution:
    def minMoves(self, nums: list[int], k: int) -> int:
        p = []
        for i, v in enumerate(nums):
            if v == 1:
                p.append(i - len(p))
        m = len(p)
        prefix = [0] * (m + 1)
        for i, v in enumerate(p):
            prefix[i + 1] = prefix[i] + v

        ans = float("inf")
        for i in range(m - k + 1):
            mid = i + k // 2
            left_count = mid - i
            right_count = i + k - 1 - mid
            left_sum = prefix[mid] - prefix[i]
            right_sum = prefix[i + k] - prefix[mid + 1]
            cost = p[mid] * left_count - left_sum + right_sum - p[mid] * right_count
            if cost < ans:
                ans = cost
        return int(ans)


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([1, 0, 0, 1, 0, 1], 2, 1),
        ([1, 0, 0, 0, 0, 0, 1, 1], 3, 5),
        ([1, 1, 0, 1], 2, 0),
    ]
    for i, (nums, k, expected) in enumerate(test_cases):
        result = sol.minMoves(nums, k)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
