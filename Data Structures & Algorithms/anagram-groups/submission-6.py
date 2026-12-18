class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hmap = {}
        for word in strs:
            freq = [0]*26
            for char in word:
                freq[ord(char)-ord('a')]+=1
            key = ",".join(map(str,freq))
            if key not in hmap:
                hmap[key] = []
            hmap[key].append(word)
        
        ans = []
        for key in hmap:
            ans.append(hmap[key])
        return ans