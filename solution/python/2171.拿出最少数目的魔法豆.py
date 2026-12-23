"""2171. 拿出最少数目的魔法豆"""


class Solution:
    def minimumRemoval(self, beans: list[int]) -> int:
        beans.sort()
        total = sum(beans)
        n = len(beans)
        return total - max(b * (n - i) for i, b in enumerate(beans))


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([4, 1, 6, 5], 4),
        ([2, 10, 3, 2], 7),
    ]
    for i, (beans, expected) in enumerate(test_cases):
        result = sol.minimumRemoval(beans[:])
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
