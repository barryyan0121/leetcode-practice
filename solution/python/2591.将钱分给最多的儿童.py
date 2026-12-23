"""2591. 将钱分给最多的儿童"""


class Solution:
    def distMoney(self, money: int, children: int) -> int:
        if money < children:
            return -1
        money -= children
        cnt = min(money // 7, children)
        money -= cnt * 7
        rem = children - cnt
        if (rem == 0 and money > 0) or (rem == 1 and money == 3):
            cnt -= 1
        return cnt


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        (20, 3, 1),
        (16, 2, 2),
        (1, 2, -1),
        (12, 2, 0),
    ]
    for idx, (money, children, expected) in enumerate(test_cases):
        result = solution.distMoney(money, children)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
