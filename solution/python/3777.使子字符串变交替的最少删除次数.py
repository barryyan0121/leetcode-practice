"""3777. 使子字符串变交替的最少删除次数"""


class Solution:
    def minDeletions(self, s: str, queries: list[list[int]]) -> list[int]:
        n = len(s)
        same = [0] * n
        bit = [0] * (n + 1)

        def add(i: int, delta: int) -> None:
            while i <= n:
                bit[i] += delta
                i += i & -i

        def query(i: int) -> int:
            res = 0
            while i > 0:
                res += bit[i]
                i -= i & -i
            return res

        for i in range(1, n):
            if s[i] == s[i - 1]:
                same[i] = 1
                add(i + 1, 1)

        ans = []
        for q in queries:
            if q[0] == 1:
                j = q[1]
                if j > 0:
                    delta = 1 - 2 * same[j]
                    same[j] ^= 1
                    add(j + 1, delta)
                if j + 1 < n:
                    delta = 1 - 2 * same[j + 1]
                    same[j + 1] ^= 1
                    add(j + 2, delta)
            else:
                _, l, r = q
                ans.append(query(r + 1) - query(l + 1))
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ("ABA", [[2, 1, 2], [1, 1], [2, 0, 2]], [0, 2]),
        ("ABB", [[2, 0, 2], [1, 2], [2, 0, 2]], [1, 0]),
        ("BABA", [[2, 0, 3], [1, 1], [2, 1, 3]], [0, 1]),
    ]
    for idx, (s, queries, expected) in enumerate(test_cases):
        result = sol.minDeletions(s, queries)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
