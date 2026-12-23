"""3646. 下一个特殊回文数"""

from itertools import permutations


class Solution:
    def specialPalindrome(self, n: int) -> int:
        # Total digits can be at most 17 (since n <= 10^15 -> answer <= 10^16 or 17 digits)
        best = float("inf")

        def generate(digits: list[int], odd_digit: int) -> None:
            nonlocal best
            half_len = len(digits)
            if half_len * 2 + (1 if odd_digit != -1 else 0) > 16:
                # Could still be needed if n is near 10^15; check up to 17
                pass
            seen: set[tuple[int, ...]] = set()
            for perm in permutations(digits):
                if perm in seen:
                    continue
                seen.add(perm)
                left = "".join(str(d) for d in perm)
                mid = str(odd_digit) if odd_digit != -1 else ""
                num = int(left + mid + left[::-1])
                if num > n and num < best:
                    best = num

        # Enumerate subsets of {1..9} with at most one odd digit
        s_len = len(str(n))
        for mask in range(1, 1 << 9):
            total_len = 0
            odd_digit = -1
            valid = True
            for bit in range(9):
                if (mask >> bit) & 1:
                    d = bit + 1
                    total_len += d
                    if d % 2 == 1:
                        if odd_digit != -1:
                            valid = False
                            break
                        odd_digit = d
            if not valid or total_len < s_len or total_len > max(s_len + 2, 16):
                continue
            half_digits: list[int] = []
            for bit in range(9):
                if (mask >> bit) & 1:
                    d = bit + 1
                    half_digits.extend([d] * (d // 2))
            if (
                total_len > s_len
                and best != float("inf")
                and total_len > len(str(int(best)))
            ):
                continue
            generate(half_digits, odd_digit)

        return int(best)


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        (2, 22),
        (33, 212),
    ]
    for idx, (n, expected) in enumerate(test_cases):
        result = solution.specialPalindrome(n)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
