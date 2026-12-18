class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hmap1 = {}
        hmap2 = {}
        if len(s)!=len(t):
            return False
        
        for i in range(len(s)):
            hmap1[s[i]] = hmap1.get(s[i],0)+1
            hmap2[t[i]] = hmap2.get(t[i],0)+1
        
        for key in hmap1:
            if hmap2.get(key)!=hmap1[key]:
                return False
        return True
        