class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        prefix = [1]*n
        # postfix = [1]*n
        for i in range(1,n):
            prefix[i] = prefix[i-1]*nums[i-1]

        postfix = 1
        for j in range(n-2,-1,-1):
            val = postfix*nums[j+1]
            prefix[j] = val*prefix[j]
            postfix = val

        return prefix