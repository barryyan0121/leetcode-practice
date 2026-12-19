"""1441. 用栈操作构建数组"""


class Solution:
    def buildArray(self, target: list[int], n: int) -> list[str]:
        ops: list[str] = []
        cur = 1
        for num in target:
            while cur < num:
                ops.append("Push")
                ops.append("Pop")
                cur += 1
            ops.append("Push")
            cur += 1
        return ops


if __name__ == "__main__":
    test_cases = [
        (([1, 3], 3), ["Push", "Push", "Pop", "Push"]),
        (([1, 2, 3], 3), ["Push", "Push", "Push"]),
        (([1, 2], 4), ["Push", "Push"]),
    ]
    for _, (args, expected) in enumerate(test_cases):
        assert Solution().buildArray(*args) == expected
