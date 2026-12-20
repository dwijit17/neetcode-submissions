class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ""
        for st in strs:
            encoded+= str(len(st))+"#"+st
        return encoded
    def decode(self, s: str) -> List[str]:
        decoded = []
        i = 0
        ls = ""
        while i<len(s):
            if s[i]!="#":
                ls+=s[i]
                i+=1
                continue
            l = int(ls)
            word = s[i+1:i+1+l]
            decoded.append(word)
            ls = ""
            i = i+1+l
           
        return decoded
