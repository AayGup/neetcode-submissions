from bisect import insort
class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        nums.sort()
        self.nums = nums[-k:]
        print(self.nums)
        self.k = k

    def add(self, val: int) -> int:
        insort(self.nums, val)

        if len(self.nums) > self.k:
            self.nums.pop(0)

        return self.nums[0]
