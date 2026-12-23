"""3781. 二进制交换后的最大分数"""

import heapq


class Solution:
    def maximumScore(self, nums: list[int], s: str) -> int:
        ans = 0
        pq: list[int] = []
        for x, ch in zip(nums, s):
            heapq.heappush(pq, -x)
            if ch == "1":
                ans -= heapq.heappop(pq)
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([2, 1, 5, 2, 3], "01010", 7),
        ([4, 7, 2, 9], "0000", 0),
        ([1, 2, 3], "111", 6),
    ]
    for idx, (nums, s, expected) in enumerate(test_cases):
        result = sol.maximumScore(nums, s)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
