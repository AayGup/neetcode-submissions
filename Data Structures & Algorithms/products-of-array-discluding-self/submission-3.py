class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        p = 1
        z = 0
        for n in nums:
            if n == 0:
                z+=1
            else:
                p*=n
        if z>1:
            return [0] * len(nums)

        r = []
        for n in nums:
            if z == 0:
                r.append(p//n)
            elif n == 0:
                r.append(p)
            else:
                r.append(0)
        return r

        