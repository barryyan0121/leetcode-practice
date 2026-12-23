"""3639. 变为活跃状态的最小时间"""


class Solution:
    def minTime(self, s: str, order: list[int], k: int) -> int:
        n = len(s)
        total = n * (n + 1) // 2
        if total < k:
            return -1

        def valid_substrings(t: int) -> int:
            star = [False] * n
            for i in range(t + 1):
                star[order[i]] = True
            invalid = 0
            run = 0
            for flag in star:
                if flag:
                    invalid += run * (run + 1) // 2
                    run = 0
                else:
                    run += 1
            invalid += run * (run + 1) // 2
            return total - invalid

        left, right = 0, n - 1
        while left < right:
            mid = (left + right) // 2
            if valid_substrings(mid) >= k:
                right = mid
            else:
                left = mid + 1
        return left


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ("abc", [1, 0, 2], 2, 0),
        ("cat", [0, 2, 1], 6, 2),
        ("xy", [0, 1], 4, -1),
    ]
    for idx, (s, order, k, expected) in enumerate(test_cases):
        result = solution.minTime(s, order, k)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
