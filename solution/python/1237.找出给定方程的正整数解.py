"""1237. 找出给定方程的正整数解"""


class CustomFunction:
    def __init__(self, func):
        self._func = func

    def f(self, x: int, y: int) -> int:
        return self._func(x, y)


class Solution:
    def findSolution(self, customfunction: "CustomFunction", z: int) -> list[list[int]]:
        result: list[list[int]] = []
        x, y = 1, 1000
        while x <= 1000 and y >= 1:
            val = customfunction.f(x, y)
            if val == z:
                result.append([x, y])
                x += 1
                y -= 1
            elif val < z:
                x += 1
            else:
                y -= 1
        return result


if __name__ == "__main__":
    test_cases = [
        ((CustomFunction(lambda x, y: x + y), 5), [[1, 4], [2, 3], [3, 2], [4, 1]]),
        ((CustomFunction(lambda x, y: x * y), 5), [[1, 5], [5, 1]]),
    ]
    for _, (args, expected) in enumerate(test_cases):
        assert Solution().findSolution(*args) == expected
