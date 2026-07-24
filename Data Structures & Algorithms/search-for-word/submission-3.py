class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        
        ROWS =  len(board)
        COLS = len(board[0])
        path = set()

        def dfs(col, row, let):
            if let == len(word):
                return True
            if (row < 0 or row >= ROWS or 
            col < 0 or col >= COLS or word[let] != board[row][col]
            or (row, col) in path):
                return False

            path.add((row, col))
            res = (dfs(col + 1, row, let + 1) or
                dfs(col - 1, row, let + 1) or
                dfs(col, row + 1, let + 1) or
                dfs(col, row - 1, let + 1))
            path.remove((row, col))
            return res
            

        for row in range(ROWS):
            for col in range(COLS):
                if dfs(col, row, 0): return True
        return False
                    

