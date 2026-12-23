"""3761. 镜像对之间最小绝对距离"""


class Solution:
    def minMirrorPairDistance(self, nums: list[int]) -> int:
        last_rev: dict[int, int] = {}
        ans = float("inf")
        for j, x in enumerate(nums):
            if x in last_rev:
                dist = j - last_rev[x]
                if dist < ans:
                    ans = dist
            rev = int(str(x)[::-1])
            last_rev[rev] = j
        return -1 if ans == float("inf") else int(ans)


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([12, 21, 45, 33, 54], 1),
        ([120, 21], 1),
        ([21, 120], -1),
    ]
    for i, (nums, expected) in enumerate(test_cases):
        result = sol.minMirrorPairDistance(nums)
        assert result == expected, f"Case {i} failed: expected {expected}, got {result}"
    print(f"All {len(test_cases)} test cases passed!")
