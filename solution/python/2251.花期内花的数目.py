"""2251. 花期内花的数目"""

from bisect import bisect_left, bisect_right


class Solution:
    def fullBloomFlowers(
        self, flowers: list[list[int]], people: list[int]
    ) -> list[int]:
        starts = sorted(s for s, _ in flowers)
        ends = sorted(e for _, e in flowers)
        return [bisect_right(starts, t) - bisect_left(ends, t) for t in people]


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([[1, 6], [3, 7], [9, 12], [4, 13]], [2, 3, 7, 11], [1, 2, 2, 2]),
        ([[1, 10], [3, 3]], [3, 3, 2], [2, 2, 1]),
    ]
    for i, (flowers, people, expected) in enumerate(test_cases):
        result = sol.fullBloomFlowers(flowers, people)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
