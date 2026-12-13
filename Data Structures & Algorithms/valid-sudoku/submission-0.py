class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        seen = []
        for r in range(9):
            for c in range(9):
                v = board[r][c]
                if v != '.':
                    seen += [(r,v),(v,c),(r//3,c//3,v)]
        return len(seen) == len(set(seen))
