"""3961. 设备评分的最大和"""

from typing import List


class Solution:
    def maxRatings(self, units: List[List[int]]) -> int:
        m = len(units)
        n = len(units[0])
        if m == 1:
            return min(units[0])
        if n == 1:
            return sum(row[0] for row in units)

        min_a = 10**18
        min_b = 10**18
        sum_b = 0
        for row in units:
            a = 10**18
            b = 10**18
            for v in row:
                if v < a:
                    b = a
                    a = v
                elif v < b:
                    b = v
            if a < min_a:
                min_a = a
            if b < min_b:
                min_b = b
            sum_b += b
        return sum_b - min_b + min_a


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([[1, 3], [2, 2]], 4),
        ([[1, 2, 3], [4, 5, 6]], 6),
        ([[5, 5, 5], [1, 1, 1]], 6),
    ]
    for idx, (units, expected) in enumerate(test_cases):
        result = sol.maxRatings(units)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
