# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.


def print_hi(name):
    # Use a breakpoint in the code line below to debug your script.
    print(f'Hi, {name}')  # Press Ctrl+F8 to toggle the breakpoint.

# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    print_hi('PyCharm')

def is_valid(board, row, col, val):
    # Check row
    if val in board[row]:
        return False

    # Check column
    if val in [board[i][col] for i in range(9)]:
        return False

    # Check 3x3 square
    start_row = (row // 3) * 3
    start_col = (col // 3) * 3
    for i in range(3):
        for j in range(3):
            if board[start_row + i][start_col + j] == val:
                return False

    return True
def solve_sudoku(board):
    nor = len(board)
    noc = len(board[0])

    #      print("the id of board before transitiotion",id(board))
    #      board = [[int(cell) if cell != "." else 0 for cell in row] for row in board]
    #      print("the id of board before after transitition",id(board))

    i = 0
    while i < nor:
        j = 0
        while j < noc:
            if board[i][j] == ".":
                board[i][j] = 0
            else:
                board[i][j] = int(board[i][j])
                j += 1
        i += 1

    for i in range(9):
        for j in range(9):
            if board[i][j] == 0:
                for val in range(1, 10):
                    if is_valid(board, i, j, val):
                        board[i][j] = val
                        if solve_sudoku(board):
                            return True
                        board[i][j] = 0
                return False
#    if i == 8 and j == 8:
#      return

#    return True

    i = 0
    while i < nor:
        j = 0
        while j < noc:
            if board[i][j] == 0:
                board[i][j] = "."
            else:
                board[i][j] = str(board[i][j])
                j += 1
        i += 1
    print(board)
    return True


sample1= [["5","3",".",".","7",".",".",".","."],["6",".",".","1","9","5",".",".","."],[".","9","8",".",".",".",".","6","."],["8",".",".",".","6",".",".",".","3"],["4",".",".","8",".","3",".",".","1"],["7",".",".",".","2",".",".",".","6"],[".","6",".",".",".",".","2","8","."],[".",".",".","4","1","9",".",".","5"],[".",".",".",".","8",".",".","7","9"]]
sample2 = [[".",".",".",".",".",".",".",".","."],[".","9",".",".","1",".",".","3","."],[".",".","6",".","2",".","7",".","."],[".",".",".","3",".","4",".",".","."],["2","1",".",".",".",".",".","9","8"],[".",".",".",".",".",".",".",".","."],[".",".","2","5",".","6","4",".","."],[".","8",".",".",".",".",".","1","."],[".",".",".",".",".",".",".",".","."]]

solve_sudoku(sample1)