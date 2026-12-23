"""3953. 互质元素的最大得分"""

from typing import List


class Solution:
    def maxScore(self, nums: List[int], maxVal: int) -> int:
        n = len(nums)
        m = max(max(nums), maxVal)
        freq = [0] * (m + 1)
        for x in nums:
            freq[x] += 1

        mu = [0] * (m + 1)
        mu[1] = 1
        primes: list[int] = []
        is_comp = [False] * (m + 1)
        for i in range(2, m + 1):
            if not is_comp[i]:
                primes.append(i)
                mu[i] = -1
            for p in primes:
                ip = i * p
                if ip > m:
                    break
                is_comp[ip] = True
                if i % p == 0:
                    mu[ip] = 0
                    break
                mu[ip] = -mu[i]

        coprime = [0] * (m + 1)
        for d in range(1, m + 1):
            md = mu[d]
            if md == 0:
                continue
            cnt = 0
            for k in range(d, m + 1, d):
                cnt += freq[k]
            if cnt == 0:
                continue
            delta = md * cnt
            for k in range(d, m + 1, d):
                coprime[k] += delta

        ans = 1 if freq[1] > 0 else 0
        for v in range(2, m + 1):
            bad = n - coprime[v]
            if freq[v] > 0:
                score = v - (bad - 1)
                if score > ans:
                    ans = score
            elif v <= maxVal:
                cost = bad if bad > 0 else 1
                score = v - cost
                if score > ans:
                    ans = score
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([3, 4, 6], 5, 4),
        ([1, 2, 3], 4, 3),
        ([2, 2], 1, 1),
        ([6, 10, 15], 10, 13),
    ]
    for idx, (nums, maxVal, expected) in enumerate(test_cases):
        result = sol.maxScore(nums, maxVal)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
