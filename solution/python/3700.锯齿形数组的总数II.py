"""3700. 锯齿形数组的总数II"""


class Solution:
    def zigZagArrays(self, n: int, l: int, r: int) -> int:
        mod = 10**9 + 7
        m = r - l + 1

        # Build transition matrix T where new_up[i] = sum_{j: m - 1 - j < i} up[j]
        # i.e. i + j >= m
        T = [[1 if i + j >= m else 0 for j in range(m)] for i in range(m)]

        def mat_mul(A: list[list[int]], B: list[list[int]]) -> list[list[int]]:
            res = [[0] * m for _ in range(m)]
            for i in range(m):
                Ai = A[i]
                resi = res[i]
                for k in range(m):
                    aik = Ai[k]
                    if aik:
                        Bk = B[k]
                        for j in range(m):
                            resi[j] = (resi[j] + aik * Bk[j]) % mod
            return res

        def mat_vec(A: list[list[int]], v: list[int]) -> list[int]:
            return [sum(A[i][j] * v[j] for j in range(m)) % mod for i in range(m)]

        # Base vector for length 2: up[i] = i
        v = list(range(m))
        exp = n - 2
        while exp > 0:
            if exp & 1:
                v = mat_vec(T, v)
            T = mat_mul(T, T)
            exp >>= 1

        return (2 * sum(v)) % mod


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (3, 4, 5, 2),
        (3, 1, 3, 10),
    ]
    for i, (n, l, r, expected) in enumerate(test_cases):
        result = sol.zigZagArrays(n, l, r)
        assert result == expected, f"Case {i} failed: expected {expected}, got {result}"
    print(f"All {len(test_cases)} test cases passed!")
