"""3628. 插入一个字母的最大子序列数"""


class Solution:
    def numOfSubsequences(self, s: str) -> int:
        def count_two(a: str, b: str) -> int:
            cnt_a = 0
            res = 0
            for ch in s:
                if ch == a:
                    cnt_a += 1
                elif ch == b:
                    res += cnt_a
            return res

        l = 0
        r = s.count("T")
        base = 0
        best_c = 0
        for ch in s:
            if ch == "T":
                r -= 1
            elif ch == "C":
                base += l * r
            elif ch == "L":
                l += 1
            if l * r > best_c:
                best_c = l * r

        best_gain = max(best_c, count_two("C", "T"), count_two("L", "C"))
        return base + best_gain


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ("LLCTT", 8),
        ("LMCT", 2),
        ("LCCT", 4),
    ]
    for idx, (s, expected) in enumerate(test_cases):
        result = solution.numOfSubsequences(s)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
