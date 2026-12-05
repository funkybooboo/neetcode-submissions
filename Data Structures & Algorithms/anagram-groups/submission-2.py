from collections import defaultdict


class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:

        m: dict[str, list] = defaultdict(list)  # [ { sorted: list } ]
        for s in strs:
            k: str = "".join(sorted(s))
            m[k].append(s)

        return list(m.values())