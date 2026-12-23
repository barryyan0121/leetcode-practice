"""2178. 拆分成最多数目的正偶数之和"""


class Solution:
    def maximumEvenSplit(self, finalSum: int) -> list[int]:
        if finalSum % 2 != 0:
            return []
        res: list[int] = []
        cur = 2
        while cur <= finalSum:
            res.append(cur)
            finalSum -= cur
            cur += 2
        if finalSum > 0:
            res[-1] += finalSum
        return res


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (12, 3),
        (7, 0),
        (28, 4),
    ]
    for i, (final_sum, expected_len) in enumerate(test_cases):
        result = sol.maximumEvenSplit(final_sum)
        assert (
            len(result) == expected_len
        ), f"Test case {i} failed: expected len {expected_len}, got {result}"
        if expected_len > 0:
            assert (
                sum(result) == final_sum
                and len(set(result)) == len(result)
                and all(x > 0 and x % 2 == 0 for x in result)
            )
    print("All test cases passed!")
