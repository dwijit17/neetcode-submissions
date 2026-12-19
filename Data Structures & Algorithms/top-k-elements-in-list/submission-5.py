class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hmap = {}
        for num in nums:
            hmap[num] = hmap.get(num,0)+1

        freq = [[] for i in range(len(nums))]

        for key in hmap:
            val = hmap[key]
            freq[val-1].append(key)
        
        ans = []
        for i in range(len(nums)-1,-1,-1):
            bucket = freq[i]
            while bucket:
                if len(ans)==k:
                    break
                ans.append(bucket.pop())
        return ans
        