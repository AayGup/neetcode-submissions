class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles)

        if h == len(piles):
            return max(piles)

        while l <= r:
            mid = (l + r) // 2

            result = sum((x + mid - 1) // mid for x in piles)

            if result > h:
                l = mid + 1
            else:
                r = mid - 1

        return l
        