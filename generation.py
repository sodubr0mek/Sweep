import random

used_list = []

def find_first_empty(board):
    side = len(board)
    for y in range(side):
        try:
            x = board[y].index(0)
        except:
            pass
        else:
            return (y, x)

def check_board(board, mines):
    empty = (len(board) ** 2) - mines
    first = find_first_empty(board)

    flood(board, first[0], first[1])
    if len(used_list) == empty:
        return 1
    else:
        return 0

def flood(board, y, x):
    side = len(board)
    if((y,x) in used_list or board[y][x] == 1):
        return 0
    else:
        used_list.append((y,x))
        for i in range(-1, 2):
            for j in range(-1, 2):
                if y + i >= 0 and y + i < side and x + j >= 0 and x + j < side:
                    flood(board, y+i, x+j)

def generate(side, bombs):
    correct = 0
    if(bombs >= side **2):
        print("Error: Too much bombs")
        return 0

    while correct != 1:
        board = []
        for i in range(side):
            board.append([])
            for j in range(side):
                board[i].append(0)

        placements = []
        for i in range(bombs):
            coordinates = (random.randint(0, side-1), random.randint(0, side-1))
            while coordinates in placements:
                coordinates = (random.randint(0, side-1), random.randint(0, side-1))

            placements.append(coordinates)
            board[coordinates[0]][coordinates[1]] = 1

        if check_board(board, bombs) == 1:
            correct = 1
    return board

def print_board(board):
    for i in range(len(board)):
        row = str(board[i])
        row = row.replace(',', '')
        row = row.replace('[', '')
        row = row.replace(']', '')
        row = row.replace("'", '')
        print(row)

def count_mines(board, row, column):
    side = len(board)
    count = 0
    if board[row][column] == 1:
        return '▮'
    else:
        for added_row in range(-1, 2):
            for added_column in range(-1, 2):
                if(row + added_row >= 0 and row + added_row < side and column + added_column >= 0 and column + added_column < side):
                    if board[row + added_row][column + added_column] == 1:
                        count = count + 1
        return count

def turn_into_pretty(board):
    side = len(board)
    new_board = [ el for el in board ]
    for row in range(side):
        for column in range(side):
            new_board[row][column] = count_mines(board, row, column)
    return new_board


side = 8
board = generate(side, (side**2)//4)
print_board(board)


rowp = 3
colp = 4
for i in range(-1, 2):
    for j in range(-1, 2):
        if(rowp + i >= 0 and rowp + i < side and colp + i >= 0 and colp + i < side):
            if board[rowp + i][colp + j] == 1:
                print(rowp + i, colp + j)
print(' ')
board = turn_into_pretty(board)
print_board(board)

#somehow still doesnt work