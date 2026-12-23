"""2400. 恰好移动 k 步到达某一位置的方法数目"""

from math import comb


class Solution:
    def numberOfWays(self, startPos: int, endPos: int, k: int) -> int:
        mod = 10**9 + 7
        d = abs(endPos - startPos)
        if d > k or (k - d) % 2 != 0:
            return 0
        return comb(k, (k + d) // 2) % mod


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (1, 2, 3, 3),
        (2, 5, 10, 0),
    ]
    for i, (start, end, k, expected) in enumerate(test_cases):
        result = sol.numberOfWays(start, end, k)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
