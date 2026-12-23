"""3337. 字符串转换后的长度 II"""


class Solution:
    def lengthAfterTransformations(self, s: str, t: int, nums: list[int]) -> int:
        mod = 10**9 + 7

        def mul(a: list[list[int]], b: list[list[int]]) -> list[list[int]]:
            res = [[0] * 26 for _ in range(26)]
            for i in range(26):
                ai = a[i]
                ri = res[i]
                for k in range(26):
                    if ai[k]:
                        aik = ai[k]
                        bk = b[k]
                        for j in range(26):
                            ri[j] = (ri[j] + aik * bk[j]) % mod
            return res

        mat = [[0] * 26 for _ in range(26)]
        for i, cnt in enumerate(nums):
            for step in range(1, cnt + 1):
                mat[(i + step) % 26][i] = 1

        # Compute mat^t
        res = [[1 if i == j else 0 for j in range(26)] for i in range(26)]
        base = mat
        exp = t
        while exp > 0:
            if exp & 1:
                res = mul(res, base)
            base = mul(base, base)
            exp >>= 1

        freq = [0] * 26
        for ch in s:
            freq[ord(ch) - ord("a")] += 1

        ans = 0
        for i in range(26):
            for j in range(26):
                ans = (ans + res[i][j] * freq[j]) % mod
        return ans


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        (
            "abcyy",
            2,
            [
                1,
                1,
                1,
                1,
                1,
                1,
                1,
                1,
                1,
                1,
                1,
                1,
                1,
                1,
                1,
                1,
                1,
                1,
                1,
                1,
                1,
                1,
                1,
                1,
                1,
                2,
            ],
            7,
        ),
        (
            "azbk",
            1,
            [
                2,
                2,
                2,
                2,
                2,
                2,
                2,
                2,
                2,
                2,
                2,
                2,
                2,
                2,
                2,
                2,
                2,
                2,
                2,
                2,
                2,
                2,
                2,
                2,
                2,
                2,
            ],
            8,
        ),
    ]
    for idx, (s, t, nums, expected) in enumerate(test_cases):
        result = solution.lengthAfterTransformations(s, t, nums)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
