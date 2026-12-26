class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s = set(nums)
        ans = 0
        for ele in s:
            val = ele
            streak = 0
            if (val-1) not in s:
                while (val in s):
                    streak+=1
                    val+=1
            ans = max(ans,streak)
        return ans