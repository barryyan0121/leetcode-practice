"""2048. 下一个更大的数值平衡数"""

from collections import Counter


class Solution:
    def nextBeautifulNumber(self, n: int) -> int:
        x = n + 1
        while True:
            cnt = Counter(str(x))
            if all(int(d) == c for d, c in cnt.items()):
                return x
            x += 1


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (1, 22),
        (1000, 1333),
        (3000, 3133),
    ]
    for i, (n, expected) in enumerate(test_cases):
        result = sol.nextBeautifulNumber(n)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
