"""3399. 字符相同的最短子字符串 II"""


class Solution:
    def minLength(self, s: str, numOps: int) -> int:
        n = len(s)

        def can(limit: int) -> bool:
            if limit == 1:
                c0 = sum((int(ch) ^ (i & 1)) for i, ch in enumerate(s))
                return min(c0, n - c0) <= numOps
            ops = 0
            run = 1
            for i in range(1, n):
                if s[i] == s[i - 1]:
                    run += 1
                else:
                    ops += run // (limit + 1)
                    run = 1
            ops += run // (limit + 1)
            return ops <= numOps

        left, right = 1, n
        while left < right:
            mid = (left + right) // 2
            if can(mid):
                right = mid
            else:
                left = mid + 1
        return left


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ("000001", 1, 2),
        ("0000", 2, 1),
        ("0101", 0, 1),
    ]
    for idx, (s, numOps, expected) in enumerate(test_cases):
        result = solution.minLength(s, numOps)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
