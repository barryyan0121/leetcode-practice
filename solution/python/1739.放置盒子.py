"""1739. 放置盒子"""


class Solution:
    def minimumBoxes(self, n: int) -> int:
        cur = 0
        i = 0
        j = 0
        while cur + (i + 1) * (i + 2) // 2 <= n:
            i += 1
            cur += i * (i + 1) // 2
        ans = i * (i + 1) // 2
        while cur < n:
            j += 1
            cur += j
            ans += 1
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (3, 3),
        (4, 3),
        (10, 6),
        (15, 9),
    ]
    for i, (n, expected) in enumerate(test_cases):
        result = sol.minimumBoxes(n)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
