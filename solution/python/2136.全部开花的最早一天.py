"""2136. 全部开花的最早一天"""


class Solution:
    def earliestFullBloom(self, plantTime: list[int], growTime: list[int]) -> int:
        pairs = sorted(zip(growTime, plantTime), reverse=True)
        cur = 0
        ans = 0
        for g, p in pairs:
            cur += p
            if cur + g > ans:
                ans = cur + g
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([1, 4, 3], [2, 3, 1], 9),
        ([1, 2, 3, 2], [2, 1, 2, 1], 9),
        ([1], [1], 2),
    ]
    for i, (plant, grow, expected) in enumerate(test_cases):
        result = sol.earliestFullBloom(plant, grow)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
