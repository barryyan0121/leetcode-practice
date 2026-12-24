"""3984. 可整除游戏"""


class Solution:
    def divisibleGame(self, nums: list[int]) -> int:
        mod = 10**9 + 7
        n = len(nums)
        pref = [0] * (n + 1)
        for i, x in enumerate(nums):
            pref[i + 1] = pref[i] + x

        prime_pos: dict[int, list[int]] = {}
        for i, x in enumerate(nums):
            v = x
            d = 2
            while d * d <= v:
                if v % d == 0:
                    prime_pos.setdefault(d, []).append(i)
                    while v % d == 0:
                        v //= d
                d += 1 if d == 2 else 2
            if v > 1:
                prime_pos.setdefault(v, []).append(i)

        if not prime_pos:
            return (-min(nums) * 2) % mod

        best_diff = -(10**30)
        best_k = 2
        for p, pos in prime_pos.items():
            cur = nums[pos[0]]
            best_p = cur
            for idx in range(1, len(pos)):
                prev_i = pos[idx - 1]
                cur_i = pos[idx]
                gap = pref[cur_i] - pref[prev_i + 1]
                cur = max(nums[cur_i], cur - gap + nums[cur_i])
                if cur > best_p:
                    best_p = cur
            if best_p > best_diff or (best_p == best_diff and p < best_k):
                best_diff = best_p
                best_k = p

        return (best_diff * best_k) % mod


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([1, 4, 6, 8], 36),
        ([2, 1, 2], 6),
        ([1], 1000000005),
    ]
    for idx, (nums, expected) in enumerate(test_cases):
        result = sol.divisibleGame(nums)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
