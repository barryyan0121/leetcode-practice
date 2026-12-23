"""2864. 最大二进制奇数"""


class Solution:
    def maximumOddBinaryNumber(self, s: str) -> str:
        ones = s.count("1")
        return "1" * (ones - 1) + "0" * (len(s) - ones) + "1"


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ("010", "001"),
        ("0101", "1001"),
    ]
    for idx, (s, expected) in enumerate(test_cases):
        result = solution.maximumOddBinaryNumber(s)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
