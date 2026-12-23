"""3726. 移除十进制表示中的所有零"""


class Solution:
    def removeZeros(self, n: int) -> int:
        return int(str(n).replace("0", ""))


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (1020030, 123),
        (1, 1),
        (100000, 1),
    ]
    for i, (n, expected) in enumerate(test_cases):
        result = sol.removeZeros(n)
        assert result == expected, f"Case {i} failed: expected {expected}, got {result}"
    print(f"All {len(test_cases)} test cases passed!")
