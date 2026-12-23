class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        hset=set(nums)
        hmap = {}
        max_cons = 0
        n = len(hset)
        for ele in hset:
            val = ele
            seq = 1
            while (val-1 in hset):
                if (val-1 in hmap):
                    seq+=hmap[val-1]
                    break
                val-=1
                seq+=1
            hmap[ele] = seq
            max_cons = max(max_cons,seq)
        return max_cons

        