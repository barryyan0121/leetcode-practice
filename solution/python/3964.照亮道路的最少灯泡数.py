"""3964. 照亮道路的最少灯泡数"""


class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)
        for i, v in enumerate(lights):
            if v > 0:
                l = max(0, i - v)
                r = min(n - 1, i + v)
                diff[l] += 1
                diff[r + 1] -= 1

        lit = [False] * n
        cur = 0
        for i in range(n):
            cur += diff[i]
            lit[i] = cur > 0

        ans = 0
        i = 0
        while i < n:
            if not lit[i]:
                ans += 1
                i += 3
            else:
                i += 1
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([0, 0, 0, 0], 2),
        ([0, 0, 0, 2, 0], 1),
        ([1, 0, 0], 1),
    ]
    for idx, (lights, expected) in enumerate(test_cases):
        result = sol.minLights(lights)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
