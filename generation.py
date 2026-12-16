import random
import copy

used_list = [] #used in the flood function

def find_first_empty(board): #finds the index of the first non-mine element
    side = len(board)
    for y in range(side):
        try:
            x = board[y].index(0)
        except:
            pass
        else:
            return (y, x)

def check_board(board, mines): #checks whether the board does not contain closed areas
    empty = (len(board) ** 2) - mines
    first = find_first_empty(board)

    flood(board, first[0], first[1])
    if len(used_list) == empty:
        return 1
    else:
        return 0

def flood(board, y, x): #used in the check_board function
    side = len(board)
    if((y,x) in used_list or board[y][x] == 1):
        return 0
    else:
        used_list.append((y,x))
        for i in range(-1, 2):
            for j in range(-1, 2):
                if y + i >= 0 and y + i < side and x + j >= 0 and x + j < side:
                    flood(board, y+i, x+j)

def generate(side, bombs): #generates a board with the side of the given lenght and a given number of bombs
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

def print_board(board): #used to print the board in a nice looking format
    for i in range(len(board)):
        row = str(board[i])
        row = row.replace(',', '')
        row = row.replace('[', '')
        row = row.replace(']', '')
        row = row.replace("'", '')
        print(row)

def count_mines(board, row, column): #used to count the mines around the square with row, column coordinates, begining at 0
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


def turn_into_pretty(board): # turns the board into nice looking board, with squares as the mines, and numbers representing
    side = len(board)        # the number of mines in close distance
    new_board = copy.deepcopy(board)
    for row in range(side):
        for column in range(side):
            new_board[row][column] = count_mines(board, row, column)
    return new_board


#uncomment the following to test the generation
# side = 12
# board = generate(side, (side ** 2)//4)
# board = turn_into_pretty(board)
# print_board(board)