"""3906. 统计网格路径中好整数的数目"""

from functools import cache


class Solution:
    def countGoodIntegersOnPath(self, l: int, r: int, directions: str) -> int:
        row = col = 0
        path_pos = {0}
        for d in directions:
            if d == "D":
                row += 1
            else:
                col += 1
            path_pos.add(row * 4 + col)

        def count(limit_num: int) -> int:
            digits = [int(ch) for ch in f"{limit_num:016d}"]

            @cache
            def dfs(idx: int, prev: int, tight: bool) -> int:
                if idx == 16:
                    return 1
                upper = digits[idx] if tight else 9
                on_path = idx in path_pos
                low = prev if on_path else 0
                total = 0
                for d in range(low, upper + 1):
                    total += dfs(
                        idx + 1,
                        d if on_path else prev,
                        tight and d == upper,
                    )
                return total

            return dfs(0, 0, True)

        return count(r) - count(l - 1)


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (8, 10, "DDDRRR", 2),
        (1, 9, "RRRDDD", 9),
        (1288561398769758, 1288561398769758, "RRRDDD", 0),
    ]
    for idx, (l, r, directions, expected) in enumerate(test_cases):
        result = sol.countGoodIntegersOnPath(l, r, directions)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
