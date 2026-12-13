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
        for i in range(n):
            ans[i] = prefix[i] * suffex[i]
        return ans

        