"""2861. 最大合金数"""


class Solution:
    def maxNumberOfAlloys(
        self,
        n: int,
        k: int,
        budget: int,
        composition: list[list[int]],
        stock: list[int],
        cost: list[int],
    ) -> int:
        ans = 0
        max_hi = min(stock) + budget
        for comp in composition:
            left, right = ans, max_hi
            while left < right:
                mid = (left + right + 1) // 2
                needed = sum(
                    max(0, comp[j] * mid - stock[j]) * cost[j] for j in range(n)
                )
                if needed <= budget:
                    left = mid
                else:
                    right = mid - 1
            ans = max(ans, left)
        return ans


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        (3, 2, 15, [[1, 1, 1], [1, 1, 10]], [0, 0, 0], [1, 2, 3], 2),
        (3, 2, 15, [[1, 1, 1], [1, 1, 10]], [0, 0, 100], [1, 2, 3], 5),
        (2, 3, 10, [[2, 1], [1, 2], [1, 1]], [1, 1], [5, 5], 2),
    ]
    for idx, (n, k, budget, composition, stock, cost, expected) in enumerate(
        test_cases
    ):
        result = solution.maxNumberOfAlloys(n, k, budget, composition, stock, cost)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
