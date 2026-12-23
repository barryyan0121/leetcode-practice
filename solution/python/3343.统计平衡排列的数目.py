"""3343. 统计平衡排列的数目"""

from math import comb


class Solution:
    def countBalancedPermutations(self, num: str) -> int:
        mod = 10**9 + 7
        digits = [int(c) for c in num]
        total = sum(digits)
        if total % 2 != 0:
            return 0
        target = total // 2
        n = len(digits)
        odd_cnt = (n + 1) // 2
        even_cnt = n // 2

        freq = [0] * 10
        for d in digits:
            freq[d] += 1

        dp = [[0] * (odd_cnt + 1) for _ in range(target + 1)]
        dp[0][0] = 1
        psum = 0
        pcnt = 0
        for d in range(10):
            cnt_d = freq[d]
            if cnt_d == 0:
                continue
            prev_total = pcnt
            psum += cnt_d * d
            pcnt += cnt_d
            ndp = [[0] * (odd_cnt + 1) for _ in range(target + 1)]
            for s in range(min(target, psum) + 1):
                for c in range(max(0, pcnt - even_cnt), min(odd_cnt, pcnt) + 1):
                    cur_even = pcnt - c
                    ways = 0
                    for k in range(min(cnt_d, c) + 1):
                        e_take = cnt_d - k
                        if e_take > cur_even:
                            continue
                        prev_s = s - k * d
                        prev_c = c - k
                        if prev_s < 0 or prev_c < 0 or prev_c > prev_total:
                            continue
                        if dp[prev_s][prev_c]:
                            w = (
                                dp[prev_s][prev_c]
                                * comb(c, k)
                                % mod
                                * comb(cur_even, e_take)
                                % mod
                            )
                            ways = (ways + w) % mod
                    ndp[s][c] = ways
            dp = ndp
        return dp[target][odd_cnt]


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ("123", 2),
        ("112", 1),
        ("12345", 0),
    ]
    for idx, (num, expected) in enumerate(test_cases):
        result = solution.countBalancedPermutations(num)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
