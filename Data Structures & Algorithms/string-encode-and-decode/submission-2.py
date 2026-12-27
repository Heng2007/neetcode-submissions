class Solution:

    def encode(self, strs: List[str]) -> str:
        output = ""
        for item in strs:
            output = output + "#1" + item
        return output

    def decode(self, s: str) -> List[str]:
        output = s.split("#1")
        return output[1:]