"""3699. 锯齿形数组的总数I"""


class Solution:
    def zigZagArrays(self, n: int, l: int, r: int) -> int:
        mod = 10**9 + 7
        m = r - l + 1
        # up[i]: count of zigzag arrays of current length ending at value i going up
        # At length 2, up[i] = i (previous value j < i)
        up = list(range(m))
        for _ in range(3, n + 1):
            nxt = [0] * m
            prefix = 0
            for i in range(m):
                nxt[i] = prefix
                # By symmetry, down[i] == up[m - 1 - i]
                prefix = (prefix + up[m - 1 - i]) % mod
            up = nxt
        return (2 * sum(up)) % mod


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
