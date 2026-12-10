import numpy as np

ROW_COUNT = 6
COLUMN_COUNT = 7

def create_board():
    board = np.zeros((ROW_COUNT,COLUMN_COUNT))
    return board

def drop_piece(board, row, col, piece):
    board[row][col] = piece


def is_valid_location(board, col):
    if col > len(board):
        return False
    if board[ROW_COUNT - 1][col] == 0:
        return True
    else:
        return False



def get_next_open_row(board, col):
    for r in range(ROW_COUNT):
        if board[r][col] == 0:
            return r


def  winning_move(board, piece):
    #checking horizotal locations
    for c in range(COLUMN_COUNT - 3):
        for r in range(ROW_COUNT):
            if board[r][c] == piece and board[r][c+1] == piece and board[r][c+2] == piece and board[r][c+3] == piece:

                return True


def print_board(board):
    print(np.flip(board, 0))

board = create_board()
print_board(board)

game_over = False

turn = 0

while not game_over:
    #need to ask for player 1 input
    if turn == 0:
        col = int(input("Player 1 Make your Selection (0-6): "))

        if is_valid_location(board, col) == True:
            row = get_next_open_row(board, col)
            drop_piece(board, row, col, 1)

            if winning_move(board, 1):
                print("Player 1 wins!")
                game_over = True


        else:
            print("Sorry, this selection is invalid")
            turn += 1
    #at some point player 2
    else:
        col = int(input("Player 2 Make your Selection: "))

        if is_valid_location(board, col):
            row = get_next_open_row(board, col)
            drop_piece(board, row, col, 2)



    print_board(board)
    turn += 1
    turn = turn % 2