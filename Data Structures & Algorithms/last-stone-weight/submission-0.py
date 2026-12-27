class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        stones = [-x for x in stones]
        heapq.heapify(stones)
        while stones:
            y = -heapq.heappop(stones)
            print("y = ",y)
            if not stones:
                return y
            x = -heapq.heappop(stones)
            print("x = ",x)
            v = y-x
            print("v = ",v)
            if v > 0:
                heapq.heappush(stones, -v)
        return 0