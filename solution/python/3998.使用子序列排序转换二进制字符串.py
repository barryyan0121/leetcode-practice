"""3998. 使用子序列排序转换二进制字符串"""

from typing import List


class Solution:
    def transformStr(self, s: str, strs: List[str]) -> List[bool]:
        n = len(s)
        pref_s = [0] * n
        cur = 0
        for i, ch in enumerate(s):
            if ch == "1":
                cur += 1
            pref_s[i] = cur
        total_ones = cur

        ans: list[bool] = []
        for t in strs:
            ones_t = t.count("1")
            q_cnt = t.count("?")
            need = total_ones - ones_t
            if need < 0 or need > q_cnt:
                ans.append(False)
                continue
            zeros_to_place = q_cnt - need
            cur_t = 0
            ok = True
            for i, ch in enumerate(t):
                if ch == "1":
                    cur_t += 1
                elif ch == "?":
                    if zeros_to_place > 0:
                        zeros_to_place -= 1
                    else:
                        cur_t += 1
                if cur_t > pref_s[i]:
                    ok = False
                    break
            ans.append(ok)
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ("101", ["1?1", "0?1", "0?0"], [True, True, False]),
        ("1100", ["0011", "11?1", "1?1?"], [True, False, True]),
        ("1010", ["0011"], [True]),
    ]
    for idx, (s, strs, expected) in enumerate(test_cases):
        result = sol.transformStr(s, strs)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
