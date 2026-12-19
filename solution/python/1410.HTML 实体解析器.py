"""1410. HTML 实体解析器"""


class Solution:
    def entityParser(self, text: str) -> str:
        entities = {
            "&quot;": '"',
            "&apos;": "'",
            "&amp;": "&",
            "&gt;": ">",
            "&lt;": "<",
            "&frasl;": "/",
        }
        result: list[str] = []
        i, n = 0, len(text)
        while i < n:
            matched = False
            if text[i] == "&":
                for token, char in entities.items():
                    if text.startswith(token, i):
                        result.append(char)
                        i += len(token)
                        matched = True
                        break
            if not matched:
                result.append(text[i])
                i += 1
        return "".join(result)


if __name__ == "__main__":
    test_cases = [
        (
            "&amp; is an HTML entity but &ambassador; is not.",
            "& is an HTML entity but &ambassador; is not.",
        ),
        (
            "and I quote: &quot;...&quot;",
            'and I quote: "..."',
        ),
        (
            "Stay home! Practice on Leetcode :)",
            "Stay home! Practice on Leetcode :)",
        ),
        (
            "x &gt; y &amp;&amp; x &lt; y is always false",
            "x > y && x < y is always false",
        ),
        (
            "leetcode.com&frasl;problemset&frasl;all",
            "leetcode.com/problemset/all",
        ),
        (
            "&amp;gt;",
            "&gt;",
        ),
    ]
    for _, (text, expected) in enumerate(test_cases):
        assert Solution().entityParser(text) == expected
