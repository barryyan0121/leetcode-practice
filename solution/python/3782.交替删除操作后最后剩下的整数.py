"""3782. 交替删除操作后最后剩下的整数"""


class Solution:
    def lastInteger(self, n: int) -> int:
        head = 1
        step = 1
        rem = n
        from_left = True
        while rem > 1:
            if not from_left and rem % 2 == 0:
                head += step
            rem = (rem + 1) // 2
            step *= 2
            from_left = not from_left
        return head


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (8, 3),
        (5, 1),
        (1, 1),
        (2, 1),
    ]
    for idx, (n, expected) in enumerate(test_cases):
        result = sol.lastInteger(n)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
