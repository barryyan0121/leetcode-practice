"""1663. 具有给定数值的最小字符串"""


class Solution:
    def getSmallestString(self, n: int, k: int) -> str:
        res = ["a"] * n
        rem = k - n
        idx = n - 1
        while rem > 0:
            add = min(25, rem)
            res[idx] = chr(ord("a") + add)
            rem -= add
            idx -= 1
        return "".join(res)


if __name__ == "__main__":
    test_cases = [
        ((3, 27), "aay"),
        ((5, 73), "aaszz"),
    ]
    for _, (args, expected) in enumerate(test_cases):
        assert Solution().getSmallestString(*args) == expected
