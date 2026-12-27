class Solution:

    def encode(self, strs: List[str]) -> str:
        output = ""
        for item in strs:
            output = output+ f"{len(item)}#"+item
        return output
    def decode(self, s: str) -> List[str]:
        output = []
        while s != "":
            j = s.index("#")
            output.append(s[j+1:j+1+int(s[:j])])
            s = s[int(s[:j])+j+1:]
        return output