"""3890. 可由多种立方和构造的整数"""

from collections import defaultdict


class Solution:
    def findGoodIntegers(self, n: int) -> list[int]:
        cubes = []
        a = 1
        while a * a * a < n:
            cubes.append(a * a * a)
            a += 1

        counts: dict[int, int] = defaultdict(int)
        m = len(cubes)
        for i in range(m):
            ci = cubes[i]
            if ci * 2 > n:
                break
            for j in range(i, m):
                s = ci + cubes[j]
                if s > n:
                    break
                counts[s] += 1

        return sorted(x for x, c in counts.items() if c >= 2)


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (4104, [1729, 4104]),
        (578, []),
        (1729, [1729]),
    ]
    for idx, (n, expected) in enumerate(test_cases):
        result = sol.findGoodIntegers(n)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
