class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        from collections import defaultdict
        # Need default dict so missing keys start as empty sets
        cols = defaultdict(set)
        rows = defaultdict(set)
        squares = defaultdict(set)

        for r in range(9):
            for c in range(9):
                if board[r][c] == ".":
                    continue
                # Validate current sudoku board
                if (board[r][c] in rows[r] or board[r][c] in cols[c] or board[r][c] in
                    squares[(r // 3), (c // 3)]):
                    return False
                cols[c].add(board[r][c])
                rows[r].add(board[r][c])
                squares[(r // 3), (c // 3)].add(board[r][c])
        return True
                
        