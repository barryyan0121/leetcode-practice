"""3955. 成本限制的有效二进制字符串"""


class Solution:
    def generateValidStrings(self, n: int, k: int) -> list[str]:
        res: list[str] = []
        buf = ["0"] * n

        def dfs(idx: int, prev_one: bool, cost: int) -> None:
            if idx == n:
                res.append("".join(buf))
                return
            buf[idx] = "0"
            dfs(idx + 1, False, cost)
            if not prev_one and cost + idx <= k:
                buf[idx] = "1"
                dfs(idx + 1, True, cost + idx)

        dfs(0, False, 0)
        return res


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (3, 1, {"000", "010", "100"}),
        (1, 0, {"0", "1"}),
    ]
    for idx, (n, k, expected) in enumerate(test_cases):
        result = set(sol.generateValidStrings(n, k))
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
