"""2600. K 件物品的最大和"""


class Solution:
    def kItemsWithMaximumSum(
        self, numOnes: int, numZeros: int, numNegOnes: int, k: int
    ) -> int:
        if k <= numOnes:
            return k
        if k <= numOnes + numZeros:
            return numOnes
        return numOnes - (k - numOnes - numZeros)


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        (3, 2, 0, 2, 2),
        (3, 2, 0, 4, 3),
        (3, 2, 5, 7, 1),
    ]
    for idx, (numOnes, numZeros, numNegOnes, k, expected) in enumerate(test_cases):
        result = solution.kItemsWithMaximumSum(numOnes, numZeros, numNegOnes, k)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
