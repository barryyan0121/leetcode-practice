"""1702. 修改后的最大二进制字符串"""


class Solution:
    def maximumBinaryString(self, binary: str) -> str:
        first_zero = binary.find("0")
        if first_zero == -1:
            return binary
        zeros = binary.count("0", first_zero)
        if zeros <= 1:
            return binary
        n = len(binary)
        return "1" * (first_zero + zeros - 1) + "0" + "1" * (n - first_zero - zeros)


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ("000110", "111011"),
        ("01", "01"),
        ("1111", "1111"),
    ]
    for i, (binary, expected) in enumerate(test_cases):
        result = sol.maximumBinaryString(binary)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
