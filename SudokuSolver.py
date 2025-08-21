#this is to solve sudoku
class Board:
    #initializes the board by having the self.board = board
    def __init__(self, board):
        self.board = board

    #this is to turn the board into a string otherwise it will look like an object
    def __str__(self):
        board_str = ''
        for row in self.board:
            row_str = [str(i) if i else '*' for i in row]
            board_str += ' '.join(row_str)
            board_str += '\n'
        return board_str

    #this just goes through each and makes sure that every part is not 0
    def find_empty_cell(self):
        for row, contents in enumerate(self.board):
            try:
                col = contents.index(0)
                return row, col
            except ValueError:
                pass
        return None
    
    #this just takes in the row and the num in the row and makes sure it is not in the row
    def valid_in_row(self, row, num):
        return num not in self.board[row]
    
    #does the same thing makes sure it is not in the column 
    def valid_in_col(self, col, num):
        return all(self.board[row][col] != num for row in range(9))

    #just checks if it is valid in the 3 by 3 grid this one took a minute
    def valid_in_square(self, row, col, num):
        row_start = (row // 3) * 3
        col_start = (col // 3) * 3
        for row_no in range(row_start, row_start + 3):
            for col_no in range(col_start, col_start + 3):
                if self.board[row_no][col_no] == num:
                    return False
        return True

    #does everything so it checks if it is valid in the row column and square and returns it if it is all true
    def is_valid(self, empty, num):
        row, col = empty
        valid_in_row = self.valid_in_row(row, num)
        valid_in_col = self.valid_in_col(col, num)
        valid_in_square = self.valid_in_square(row, col, num)
        return all([valid_in_row, valid_in_col, valid_in_square])

    #this is the solver and what it does it checks to make sure the grid is not solved then guesses it based on if it is valid
    def solver(self):
        if (next_empty := self.find_empty_cell()) is None:
            return True
        for guess in range(1, 10):
            if self.is_valid(next_empty, guess):
                row, col = next_empty
                self.board[row][col] = guess
                if self.solver():
                    return True
                self.board[row][col] = 0
        return False
#this just solves the board
def solve_sudoku(board):
    gameboard = Board(board)
    print(f'Puzzle: \n{gameboard}')
    if gameboard.solver():
        print(f'Solved puzzle:\n{gameboard}')
    else:
        print('Yeah this doesnt look right')
    return gameboard

puzzle = [
  [0, 0, 0, 0, 0, 0, 0, 7, 0],
  [0, 0, 0, 0, 4, 7, 0, 0, 3],
  [0, 2, 0, 0, 9, 0, 0, 4, 0],
  [0, 0, 0, 5, 0, 0, 8, 0, 1],
  [0, 1, 0, 0, 0, 3, 0, 0, 0],
  [0, 0, 9, 2, 0, 0, 0, 0, 0],
  [3, 0, 0, 0, 0, 0, 6, 0, 0],
  [4, 9, 7, 0, 0, 0, 0, 0, 0],
  [1, 0, 0, 0, 0, 0, 3, 5, 0]
]

solve_sudoku(puzzle)