class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        board[1][1]
        
        for i in range(9):
            numbers = []
            for j in range(9):
                if board[i][j] != "." and board[i][j] in numbers:
                    print("row repeat: " + str(i) + " " + str(j))
                    return False
                    
                numbers.append(board[i][j])
        
        for j in range(9):
            numbers = []
            for i in range(9):
                if board[i][j] != "." and board[i][j] in numbers:
                    print("column repeat")
                    return False                    
                    

                numbers.append(board[i][j])
        for k in range(0, 9, 3):
            for l in range(0,9,3):

                numbers = []
                for i in range(3):
                    for j in range(3):
                        if board[i+k][j+l] in numbers:
                            print("square repeat: " + str(i+k) + " " + str(j+l))
                            print(numbers)
                            return False  
                        if board[i+k][j+l] != ".":
                            numbers.append(board[i+k][j+l])

        for i in range(3):
                for j in range(3):
                    print(board[i][j+6])

        return True