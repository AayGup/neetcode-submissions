class Solution:

    def encode(self, strs: List[str]) -> str:
        result = ""
        for s in strs:
            l = len(s)
            result += str(l) + "#" + s
        return result

    def decode(self, s: str) -> List[str]:
        result = []
        i = 0
        # print(s)
        while i < len(s):
            n = s.find("#",i)
            # print(i,n)
            l = int(s[i:n])
            i = n+1
            result.append(s[i:i+l])
            i +=l
            # print(result)
        return result
