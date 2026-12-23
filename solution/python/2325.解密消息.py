"""2325. 解密消息"""


class Solution:
    def decodeMessage(self, key: str, message: str) -> str:
        mapping = {" ": " "}
        cur = ord("a")
        for ch in key:
            if ch not in mapping:
                mapping[ch] = chr(cur)
                cur += 1
        return "".join(mapping[ch] for ch in message)


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (
            "the quick brown fox jumps over the lazy dog",
            "vkbs bs t suepuv",
            "this is a secret",
        ),
        (
            "eljuxhpwnyrdgtqkviszcfmabo",
            "zwx hnfx lqantp mnoeius ycgk vcnjrdb",
            "the five boxing wizards jump quickly",
        ),
    ]
    for i, (key, message, expected) in enumerate(test_cases):
        result = sol.decodeMessage(key, message)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
