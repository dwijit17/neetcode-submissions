class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        n = len(nums)
        freq  = [[] for i in range(n)]
        hmap = {}
        for ele in nums:
            hmap[ele] = hmap.get(ele,0)+1
        
        for key in hmap:
            val = hmap[key]
            freq[val-1].append(key)
        
        ans = []
        for i in range(n-1,-1,-1):
            box = freq[i]
            while box:
                ans.append(box.pop())
                if len(ans)==k:
                    return ans
        return ans