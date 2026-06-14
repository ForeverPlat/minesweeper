import string
import random

BOARD_WIDTH = 9


# figure out how to optimize this
def draw_board():
    for i in range(1, BOARD_WIDTH):
        if i == 1:
            for j in range(BOARD_WIDTH):
                letter = string.ascii_lowercase[j]
                if j == 0:
                    print("   ", end="")
                print(letter, end=" ")
            print()

        print(str(i) + "  *" + " *" * (BOARD_WIDTH - 1))


def create_board():
    board = []

    for i in range(BOARD_WIDTH):
        row = []
        for j in range(BOARD_WIDTH):
            type = random.randint(1, 12)  # 12% chance of bombs per tile

            if type == 12:
                row.append(1)
            else:
                row.append(0)

        board.append(row)

    return board


def format(board):
    for row in range(len(board)):
        for column in range(len(board)):
            print(board[row][column], end="")
        print()


format(create_board())
