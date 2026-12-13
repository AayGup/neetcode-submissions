class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        prefix = [1] * (n + 1)
        suffex = [1] * (n + 1)
        for i in range(n):
            prefix[i + 1] = prefix[i] * nums[i]
        for i in range(n-1,-1,-1):
            suffex[i - 1] = suffex[i] * nums[i]
        ans = [1] * n
        # print(prefix,suffex)
        for i in range(n):
            # print(i,nums[i],prefix[i],suffex[i + 1])
            ans[i] = prefix[i] * suffex[i]
        return ans

        