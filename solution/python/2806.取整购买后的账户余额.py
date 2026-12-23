"""2806. 取整购买后的账户余额"""


class Solution:
    def accountBalanceAfterPurchase(self, purchaseAmount: int) -> int:
        return 100 - ((purchaseAmount + 5) // 10) * 10


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        (9, 90),
        (15, 80),
        (10, 90),
    ]
    for idx, (purchaseAmount, expected) in enumerate(test_cases):
        result = solution.accountBalanceAfterPurchase(purchaseAmount)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
