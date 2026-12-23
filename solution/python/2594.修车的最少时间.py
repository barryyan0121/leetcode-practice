"""2594. 修车的最少时间"""

from math import isqrt


class Solution:
    def repairCars(self, ranks: list[int], cars: int) -> int:
        left, right = 1, min(ranks) * cars * cars
        while left < right:
            mid = (left + right) // 2
            if sum(isqrt(mid // r) for r in ranks) >= cars:
                right = mid
            else:
                left = mid + 1
        return left


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([4, 2, 3, 1], 10, 16),
        ([5, 1, 8], 6, 16),
    ]
    for idx, (ranks, cars, expected) in enumerate(test_cases):
        result = solution.repairCars(ranks, cars)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
