class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n = len(temperatures)
        col = [[temperatures[0],0]]
        result = [0]*n
        for i in range(1,n):
            curr = temperatures[i]
            while col:
                if curr > col[-1][0]:
                    ind = col.pop()
                    result[ind[1]] = i-ind[1]
                else:
                    break
            col.append([curr,i])
        return result
        