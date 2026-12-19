"""1652. 拆炸弹"""


class Solution:
    def decrypt(self, code: list[int], k: int) -> list[int]:
        n = len(code)
        if k == 0:
            return [0] * n
        res = [0] * n
        for i in range(n):
            if k > 0:
                res[i] = sum(code[(i + d) % n] for d in range(1, k + 1))
            else:
                res[i] = sum(code[(i - d) % n] for d in range(1, -k + 1))
        return res


if __name__ == "__main__":
    test_cases = [
        (([5, 7, 1, 4], 3), [12, 10, 16, 13]),
        (([1, 2, 3, 4], 0), [0, 0, 0, 0]),
        (([2, 4, 9, 3], -2), [12, 5, 6, 13]),
    ]
    for _, (args, expected) in enumerate(test_cases):
        assert Solution().decrypt(*args) == expected
