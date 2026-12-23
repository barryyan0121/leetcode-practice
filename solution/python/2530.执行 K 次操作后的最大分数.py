"""2530. 执行 K 次操作后的最大分数"""

import heapq


class Solution:
    def maxKelements(self, nums: list[int], k: int) -> int:
        heap = [-x for x in nums]
        heapq.heapify(heap)
        ans = 0
        for _ in range(k):
            val = -heapq.heappop(heap)
            ans += val
            heapq.heappush(heap, -((val + 2) // 3))
        return ans


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([10, 10, 10, 10, 10], 5, 50),
        ([1, 10, 3, 3, 3], 3, 17),
    ]
    for idx, (nums, k, expected) in enumerate(test_cases):
        result = solution.maxKelements(nums, k)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
