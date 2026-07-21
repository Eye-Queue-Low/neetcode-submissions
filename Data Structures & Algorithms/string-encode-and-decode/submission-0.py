class Solution:

    def encode(self, strs: List[str]) -> str:
        msg = ""

        for s in strs:
            msg += s
            msg += "8==>"
        
        return msg

    def decode(self, s: str) -> List[str]:
        inter = s.split("8==>")
        inter.pop()
        return inter