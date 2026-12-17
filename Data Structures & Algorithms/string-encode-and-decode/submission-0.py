class Solution:
    def encode(self, strs: list[str]) -> str:
        return "".join(f"{len(s)}#{s}" for s in strs)

    def decode(self, s: str) -> list[str]:
        res = []
        i = 0
        n = len(s)

        while i < n:
            j = s.find("#", i)
            length = int(s[i:j])
            start = j + 1
            res.append(s[start : start + length])
            i = start + length

        return res