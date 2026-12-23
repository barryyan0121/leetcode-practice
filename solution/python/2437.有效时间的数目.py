"""2437. 有效时间的数目"""


class Solution:
    def countTime(self, time: str) -> int:
        ans = 0
        for h in range(24):
            for m in range(60):
                cand = f"{h:02d}:{m:02d}"
                if all(t == "?" or t == c for t, c in zip(time, cand)):
                    ans += 1
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ("?5:00", 2),
        ("0?:0?", 100),
        ("??:??", 1440),
    ]
    for i, (time, expected) in enumerate(test_cases):
        result = sol.countTime(time)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
