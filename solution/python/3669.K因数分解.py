"""3669. K因数分解"""

from math import isqrt


class Solution:
    def minDifference(self, n: int, k: int) -> list[int]:
        divisors = []
        for i in range(1, isqrt(n) + 1):
            if n % i == 0:
                divisors.append(i)
                if i * i != n:
                    divisors.append(n // i)
        divisors.sort()

        best_diff = n
        best_split: list[int] = []
        path: list[int] = []

        def dfs(rem: int, left: int, start_idx: int) -> None:
            nonlocal best_diff, best_split
            if left == 1:
                if rem >= path[-1]:
                    diff = rem - path[0]
                    if diff < best_diff:
                        best_diff = diff
                        best_split = path + [rem]
                return

            for idx in range(start_idx, len(divisors)):
                d = divisors[idx]
                if d**left > rem:
                    break
                if rem % d != 0:
                    continue
                if path and rem - path[0] < best_diff:
                    pass
                path.append(d)
                dfs(rem // d, left - 1, idx)
                path.pop()

        dfs(n, k, 0)
        return best_split


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (100, 2, 0),
        (44, 3, 9),
    ]
    for i, (n, k, expected_diff) in enumerate(test_cases):
        result = sol.minDifference(n, k)
        assert len(result) == k, f"Case {i} length mismatch: {result}"
        prod = 1
        for x in result:
            assert x > 0
            prod *= x
        assert prod == n, f"Case {i} product mismatch: {result}"
        diff = max(result) - min(result)
        assert (
            diff == expected_diff
        ), f"Case {i} diff failed: expected {expected_diff}, got {diff} ({result})"
    print(f"All {len(test_cases)} test cases passed!")
