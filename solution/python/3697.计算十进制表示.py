"""3697. 计算十进制表示"""


class Solution:
    def decimalRepresentation(self, n: int) -> list[int]:
        ans: list[int] = []
        p = 1
        while n > 0:
            d = n % 10
            if d:
                ans.append(d * p)
            n //= 10
            p *= 10
        ans.reverse()
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (537, [500, 30, 7]),
        (102, [100, 2]),
        (6, [6]),
    ]
    for i, (n, expected) in enumerate(test_cases):
        result = sol.decimalRepresentation(n)
        assert result == expected, f"Case {i} failed: expected {expected}, got {result}"
    print(f"All {len(test_cases)} test cases passed!")
