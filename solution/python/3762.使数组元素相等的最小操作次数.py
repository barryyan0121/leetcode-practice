"""3762. 使数组元素相等的最小操作次数"""


class Solution:
    def minOperations(
        self, nums: list[int], k: int, queries: list[list[int]]
    ) -> list[int]:
        n = len(nums)
        bad = [0] * (n + 1)
        for i in range(1, n):
            bad[i + 1] = bad[i] + (1 if nums[i] % k != nums[i - 1] % k else 0)

        vals = [x // k for x in nums]
        uniq = sorted(set(vals))
        m = len(uniq)
        rank_of = {v: i for i, v in enumerate(uniq)}

        # Persistent segment tree stored in flat arrays
        left_ch = [0]
        right_ch = [0]
        cnt_arr = [0]
        sum_arr = [0]

        def update(prev: int, l: int, r: int, pos: int, val: int) -> int:
            node = len(left_ch)
            left_ch.append(left_ch[prev])
            right_ch.append(right_ch[prev])
            cnt_arr.append(cnt_arr[prev] + 1)
            sum_arr.append(sum_arr[prev] + val)
            if l < r:
                mid = (l + r) // 2
                if pos <= mid:
                    left_ch[node] = update(left_ch[prev], l, mid, pos, val)
                else:
                    right_ch[node] = update(right_ch[prev], mid + 1, r, pos, val)
            return node

        roots = [0] * (n + 1)
        pref_sum = [0] * (n + 1)
        for i, v in enumerate(vals):
            roots[i + 1] = update(roots[i], 0, m - 1, rank_of[v], v)
            pref_sum[i + 1] = pref_sum[i] + v

        ans: list[int] = []
        for l, r in queries:
            if bad[r + 1] - bad[l + 1] > 0:
                ans.append(-1)
                continue
            length = r - l + 1
            kth = (length + 1) // 2
            u = roots[l]
            v = roots[r + 1]
            lo, hi = 0, m - 1
            left_cnt = 0
            left_sum = 0
            while lo < hi:
                mid = (lo + hi) // 2
                c_left = cnt_arr[left_ch[v]] - cnt_arr[left_ch[u]]
                if kth <= c_left:
                    u = left_ch[u]
                    v = left_ch[v]
                    hi = mid
                else:
                    kth -= c_left
                    left_cnt += c_left
                    left_sum += sum_arr[left_ch[v]] - sum_arr[left_ch[u]]
                    u = right_ch[u]
                    v = right_ch[v]
                    lo = mid + 1
            med = uniq[lo]
            left_cnt += kth
            left_sum += kth * med
            total_sum = pref_sum[r + 1] - pref_sum[l]
            right_cnt = length - left_cnt
            right_sum = total_sum - left_sum
            cost = (left_cnt * med - left_sum) + (right_sum - right_cnt * med)
            ans.append(cost)

        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([1, 4, 7], 3, [[0, 1], [0, 2]], [1, 2]),
        ([1, 2, 4], 2, [[0, 2], [0, 0], [1, 2]], [-1, 0, 1]),
    ]
    for i, (nums, k, queries, expected) in enumerate(test_cases):
        result = sol.minOperations(nums, k, queries)
        assert result == expected, f"Case {i} failed: expected {expected}, got {result}"
    print(f"All {len(test_cases)} test cases passed!")
