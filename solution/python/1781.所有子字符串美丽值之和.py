"""1781. 所有子字符串美丽值之和"""


class Solution:
    def beautySum(self, s: str) -> int:
        n = len(s)
        ans = 0
        for i in range(n):
            cnt = [0] * 26
            max_freq = 0
            for j in range(i, n):
                idx = ord(s[j]) - ord("a")
                cnt[idx] += 1
                if cnt[idx] > max_freq:
                    max_freq = cnt[idx]
                min_freq = min(c for c in cnt if c > 0)
                ans += max_freq - min_freq
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ("aabcb", 5),
        ("aabcbaa", 17),
    ]
    for i, (s, expected) in enumerate(test_cases):
        result = sol.beautySum(s)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
