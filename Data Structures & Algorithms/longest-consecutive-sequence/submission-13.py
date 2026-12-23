class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        hset = set(nums)
        max_len = 0
        for ele in hset:
            val = ele
            seq = 1
            if val+1 not in hset:
                while (val-1) in hset:
                    val-=1
                    seq+=1
            
            max_len = max(max_len,seq)
        return max_len
        