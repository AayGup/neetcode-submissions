class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        lr,lc = len(matrix),len(matrix[0])
        def binary_search(l, r):
            if l > r:
                return False

            mid = (l + r) // 2
            row = mid//lc
            col = mid%lc

            if matrix[row][col] == target:
                return True
            elif matrix[row][col] > target:
                return binary_search(l, mid - 1)
            else:
                return binary_search(mid + 1, r)

        return binary_search(0, lr*lc - 1)
        