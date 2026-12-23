"""3945. 计算数字频率得分"""


class Solution:
    def digitFrequencyScore(self, n: int) -> int:
        return sum(int(ch) for ch in str(n))


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (122, 5),
        (101, 2),
        (999, 27),
    ]
    for idx, (n, expected) in enumerate(test_cases):
        result = sol.digitFrequencyScore(n)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
