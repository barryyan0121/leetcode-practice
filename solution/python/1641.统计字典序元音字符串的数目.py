"""1641. 统计字典序元音字符串的数目"""

import math


class Solution:
    def countVowelStrings(self, n: int) -> int:
        return math.comb(n + 4, 4)


if __name__ == "__main__":
    test_cases = [
        (1, 5),
        (2, 15),
        (33, 66045),
    ]
    for _, (n, expected) in enumerate(test_cases):
        assert Solution().countVowelStrings(n) == expected
