class Solution:
    def __init__(self) -> None:
        self.delim: str = "#"

    def encode(self, strs: list[str]) -> str:
        r: str = ""
        for s in strs:
            r += str(len(s)) + self.delim + s
        return r

    def decode(self, s: str) -> list[str]:
        strs: list[str] = []
        i = 0
        while i < len(s):
            s_n: str = ""
            while s[i] != self.delim:
                s_n += s[i]
                i += 1
            i += 1  # skip the delim
            n: int = int(s_n)
            strs.append(s[i : i + n])
            i += n

        return strs