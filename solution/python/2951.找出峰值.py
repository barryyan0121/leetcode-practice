"""2951. 找出峰值"""


class Solution:
    def findPeaks(self, mountain: list[int]) -> list[int]:
        return [
            i
            for i in range(1, len(mountain) - 1)
            if mountain[i] > mountain[i - 1] and mountain[i] > mountain[i + 1]
        ]


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([2, 4, 4], []),
        ([1, 4, 3, 8, 5], [1, 3]),
    ]
    for idx, (mountain, expected) in enumerate(test_cases):
        result = solution.findPeaks(mountain)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
