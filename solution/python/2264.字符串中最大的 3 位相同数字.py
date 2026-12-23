"""2264. 字符串中最大的 3 位相同数字"""


class Solution:
    def largestGoodInteger(self, num: str) -> str:
        best = ""
        for i in range(len(num) - 2):
            if num[i] == num[i + 1] == num[i + 2]:
                cand = num[i : i + 3]
                if cand > best:
                    best = cand
        return best


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ("6777133339", "777"),
        ("2300019", "000"),
        ("42352338", ""),
    ]
    for i, (num, expected) in enumerate(test_cases):
        result = sol.largestGoodInteger(num)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
