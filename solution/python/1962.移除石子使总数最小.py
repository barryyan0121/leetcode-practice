"""1962. 移除石子使总数最小"""

import heapq


class Solution:
    def minStoneSum(self, piles: list[int], k: int) -> int:
        heap = [-p for p in piles]
        heapq.heapify(heap)
        for _ in range(k):
            largest = -heapq.heappop(heap)
            heapq.heappush(heap, -(largest - largest // 2))
        return -sum(heap)


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([5, 4, 9], 2, 12),
        ([4, 3, 6, 7], 3, 12),
    ]
    for i, (piles, k, expected) in enumerate(test_cases):
        result = sol.minStoneSum(piles, k)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
