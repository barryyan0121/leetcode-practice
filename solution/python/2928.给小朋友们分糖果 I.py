"""2928. 给小朋友们分糖果 I"""


class Solution:
    def distributeCandies(self, n: int, limit: int) -> int:
        def comb2(x: int) -> int:
            return x * (x - 1) // 2 if x >= 2 else 0

        return (
            comb2(n + 2)
            - 3 * comb2(n - (limit + 1) + 2)
            + 3 * comb2(n - 2 * (limit + 1) + 2)
            - comb2(n - 3 * (limit + 1) + 2)
        )


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        (5, 2, 3),
        (3, 3, 10),
    ]
    for idx, (n, limit, expected) in enumerate(test_cases):
        result = solution.distributeCandies(n, limit)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
