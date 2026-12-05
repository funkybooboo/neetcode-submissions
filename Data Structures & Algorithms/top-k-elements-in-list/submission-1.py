from collections import defaultdict


class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        m: dict[int, int] = defaultdict(int)  # { n: count }
        for n in nums:
            m[n] += 1

        ps: list[tuple[int, int]] = list(m.items())
        ps.sort(key=lambda kv: kv[1], reverse=True)
        ks: list[int] = [p[0] for p in ps]
        return ks[:k]  # take the top k