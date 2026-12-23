"""3629. 通过质数传送到达终点的最少跳跃次数"""

from collections import defaultdict, deque


class Solution:
    def minJumps(self, nums: list[int]) -> int:
        n = len(nums)
        if n <= 1:
            return 0
        max_val = max(nums)

        # Smallest prime factor sieve
        spf = list(range(max_val + 1))
        for i in range(2, int(max_val**0.5) + 1):
            if spf[i] == i:
                for j in range(i * i, max_val + 1, i):
                    if spf[j] == j:
                        spf[j] = i

        # Map each prime factor to indices whose value is divisible by that prime
        prime_to_idx: dict[int, list[int]] = defaultdict(list)
        for i, x in enumerate(nums):
            temp = x
            while temp > 1:
                p = spf[temp]
                prime_to_idx[p].append(i)
                while temp % p == 0:
                    temp //= p

        dist = [-1] * n
        dist[0] = 0
        q = deque([0])
        used_primes: set[int] = set()

        while q:
            i = q.popleft()
            d = dist[i]
            if i == n - 1:
                return d
            for ni in (i - 1, i + 1):
                if 0 <= ni < n and dist[ni] == -1:
                    dist[ni] = d + 1
                    q.append(ni)
            val = nums[i]
            if val >= 2 and spf[val] == val and val not in used_primes:
                used_primes.add(val)
                for ni in prime_to_idx[val]:
                    if dist[ni] == -1:
                        dist[ni] = d + 1
                        if ni == n - 1:
                            return d + 1
                        q.append(ni)
        return -1


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([1, 2, 4, 6], 2),
        ([2, 3, 4, 7, 9], 2),
        ([4, 6, 5, 8], 3),
    ]
    for idx, (nums, expected) in enumerate(test_cases):
        result = solution.minJumps(nums)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
