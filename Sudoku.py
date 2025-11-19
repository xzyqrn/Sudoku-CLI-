from random import shuffle
from time import sleep, time
from sys import exit
from copy import deepcopy

red = "\033[31m"
blue = "\033[34m"
reset = "\033[0m"
yellow = "\033[33m"
green = "\033[32m"

run = True
num_deletes = 0


def simulate_loading():
    global loading
    print("\033[H\033[J", end="") 
    loading += "."
    print(loading)
    sleep(0.2)
        

def print_welcome():
    print("\033[H\033[J", end="") 
    print("░██╗░░░░░░░██╗███████╗██╗░░░░░░█████╗░░█████╗░███╗░░░███╗███████╗  ████████╗░█████╗░")
    print("░██║░░██╗░░██║██╔════╝██║░░░░░██╔══██╗██╔══██╗████╗░████║██╔════╝  ╚══██╔══╝██╔══██╗")
    print("░╚██╗████╗██╔╝█████╗░░██║░░░░░██║░░╚═╝██║░░██║██╔████╔██║█████╗░░  ░░░██║░░░██║░░██║")
    print("░░████╔═████║░██╔══╝░░██║░░░░░██║░░██╗██║░░██║██║╚██╔╝██║██╔══╝░░  ░░░██║░░░██║░░██║")
    print("░░╚██╔╝░╚██╔╝░███████╗███████╗╚█████╔╝╚█████╔╝██║░╚═╝░██║███████╗  ░░░██║░░░╚█████╔╝")
    print("░░░╚═╝░░░╚═╝░░╚══════╝╚══════╝░╚════╝░░╚════╝░╚═╝░░░░░╚═╝╚══════╝  ░░░╚═╝░░░░╚════╝░")

    print("             ░██████╗██╗░░░██╗██████╗░░█████╗░██╗░░██╗██╗░░░██╗██╗")
    print("             ██╔════╝██║░░░██║██╔══██╗██╔══██╗██║░██╔╝██║░░░██║██║")
    print("             ╚█████╗░██║░░░██║██║░░██║██║░░██║█████═╝░██║░░░██║██║")
    print("             ░╚═══██╗██║░░░██║██║░░██║██║░░██║██╔═██╗░██║░░░██║╚═╝")
    print("             ██████╔╝╚██████╔╝██████╔╝╚█████╔╝██║░╚██╗╚██████╔╝██╗")
    print("             ╚═════╝░░╚═════╝░╚═════╝░░╚════╝░╚═╝░░╚═╝░╚═════╝░╚═╝")
    print("\n\n")
    print("██████╗░██╗░░░██╗  ██╗░░██╗███████╗░██████╗░██████╗░███╗░░██╗")
    print("██╔══██╗╚██╗░██╔╝  ╚██╗██╔╝╚════██║██╔═══██╗██╔══██╗████╗░██║")
    print("██████╦╝░╚████╔╝░  ░╚███╔╝░░░███╔═╝██║██╗██║██████╔╝██╔██╗██║")
    print("██╔══██╗░░╚██╔╝░░  ░██╔██╗░██╔══╝░░╚██████╔╝██╔══██╗██║╚████║")
    print("██████╦╝░░░██║░░░  ██╔╝╚██╗███████╗░╚═██╔═╝░██║░░██║██║░╚███║")
    print("╚═════╝░░░░╚═╝░░░  ╚═╝░░╚═╝╚══════╝░░░╚═╝░░░╚═╝░░╚═╝╚═╝░░╚══╝")

def play():
    try:
        explanation()
        percent_empty = choose_difficulty()
        board = generate_board()
        int_board = deepcopy(board)
        empty_cells(board, percent_empty, int_board)
        print_board(board)

        start = time()
        while not is_board_full(board):
            play = player_move(board, int_board)
            if play == "again":
                return
            elif play:
                player_move(board, int_board)
        end = time()
        
        elapse = end - start
        print("\nCongratulations")
        print_time(elapse)
        calculate_score(elapse, percent_empty)
        exit_or_again()
        return
    except Exception as e:
        print("An error occurred:", e)
        exit_or_again()
        return


def explanation():
    while True:
        try:
            a = input("\nDo you want to see the rules? yes/no ").lower()
            if [letter for letter in a if letter in "y n exit"]:
                if a.startswith("n"):
                    return
                elif a.startswith("y"):
                    print(f"{green}Rules{reset}:")
                    print("     Each row must contain all numbers from 1 to 9, with no repetition.")
                    print("     Each column must contain all numbers from 1 to 9, with no repetition.")
                    print("     Each of the nine 3x3 sub grids (regions) must contain all numbers from 1 to 9, with no repetition.")
                    print(f"\n{yellow}Instructions:{reset}")
                    print(f"     {green}Green{reset} is the correct answer and {red}Red{reset} is the wrong answer")
                    print("     You can change your input by over writing on it")
                    print("     Or you can delete your input by typing 0 when you enter a number")
                    print("     Type exit if you want to exit the game")
                    print(f"\n{red}Difficulty:{reset}")
                    print(f"     {green}Easy{reset} - 15% of the board are empty")
                    print(f"     {yellow}Medium{reset} - 30% of the board are empty")
                    print(f"     {red}Hard{reset} - 60% of the board are empty\n")
                    return
                elif a == "exit":
                    print("Why even start?")
                    exit()
        except Exception:
            pass


def choose_difficulty():
    global generating
    while True:
        diff = input(f"Choose a Difficulty ({green}Easy, {yellow}Medium, {red}Hard{reset})").lower()
        if diff == "easy" or diff == "medium" or diff == "hard" or diff == "demo":
            generating = "Generating board"
            for _ in range(10):
                simulate_generating_board()
                if _ == 5:
                    generating = "Generating board"
            print("\033[H\033[J", end="") 
            break
        elif diff == "exit":
            print("ok")
            exit()

    if diff == "easy":
        return 15
    elif diff == "medium":
        return 30
    elif diff == "hard":
        return 60
    elif diff == "demo":
        return 3
    

def simulate_generating_board():
    global generating
    print("\033[H\033[J", end="") 
    generating += "."
    print(generating)
    sleep(.2)

def generate_board():
    board = [[0]*9 for _ in range(9)]
    fill_board(board)
    return board


def fill_board(board):
    for row in range(9):
        for column in range(9):
            if board[row][column] == 0:
                nums = list(range(1, 10))
                shuffle(nums)
                for num in nums:
                    if check_cells(board, row, column, num):
                        board[row][column] = num
                        if fill_board(board):
                            return True
                        board[row][column] = 0
                return False
    return True


def check_cells(board, row, column, num):
    for i in range(9):
        if board[row][i] == num or board[i][column] == num:
            return False
    x = (row // 3) * 3
    y = (column // 3) * 3
    for i in range(3):
        for j in range(3):
            if board[x + i][y + j] == num:
                return False
    return True


def empty_cells(board, percent_empty, int_board):
    num_cells = 81
    num_empty = int(num_cells * percent_empty / 100)
    cells = [(i, j) for i in range(9) for j in range(9)]
    shuffle(cells)
    for _ in range(num_empty):
        row, col = cells.pop()
        int_board[row][col] = 0
        board[row][col] = "."



def print_board(board):
    print("\033[H\033[J", end="")
    print("Sudoku\n")
    print(f"{red}     a  b  c  |  d  e  f  |  g  h  i")
    print(blue, " " * 2, end="" + reset)
    print(red, "-" * 33, reset)
    for i in range(len(board)):
        if i % 3 == 0 and i != 0:
            print(blue, "-" * 3, end="" + reset)
            print("-" * 33)
        print(blue, i+1, "|", end=" " + reset)

        for j in range(len(board[i])):
            if j % 3 == 0 and j != 0:
                print("|", end="  ")
            print(board[i][j], end="  ")
        print()


def player_move(board, int_board):
    global num_deletes
    while True:
        print(f"{reset}Play")
        while True:
            try:
                row = (input(blue + "Enter row (1-9): "))
                if row.isdigit():
                    row = int(row) - 1
                    if 0 <= row <= 8:
                        break
                elif row == "exit":
                    exit_or_again()
                    return "again"
            except Exception:
                pass
        while True:
            try:
                col = input(red + "Enter column (a-i): ").lower()
                col_mapping = {
                    "a": 0,
                    "b": 1,
                    "c": 2,
                    "d": 3,
                    "e": 4,
                    "f": 5,
                    "g": 6,
                    "h": 7,
                    "i": 8
                }
                if col in col_mapping:
                    colu = col_mapping[col]
                    break
                if col == "exit":
                    exit_or_again()
                    return "again"
            except Exception:
                pass
        while True:
            try:    
                num = (input(reset + "Enter a number (1-9): "))
                if num.isdigit():
                    num = int(num)
                    if 0 <= num <= 9:
                        break
                elif num == "exit":
                    exit_or_again()
                    return "again"
            except Exception:
                pass

        if board[row][colu] == "." and num != 0:
            add_input(board, row, colu, num, int_board)
            return
        elif num == 0 and str(board[row][colu]).endswith(f"\x1b[0m"):
            delete_input(board, row, colu, int_board)
            return
        elif num == 0 and board[row][colu] == ".":
            print("It's empty")
            return
        elif num != 0 and str(board[row][colu]).endswith(f"\x1b[0m"):
            num_deletes += 1
            add_input(board, row, colu, num, int_board)
            return
        elif num == 0 and isinstance(board[row][colu], int):
            print("You can't delete a givens")
            return
        else:
            print("Invalid move! Try again.")
            return


def add_input(board, row, col, num, int_board: int):
    int_board[row][col] = 0
    board[row][col] = "."
    if check_cells(int_board, row, col, num):
        int_board[row][col] = num
        board[row][col] = f"{green}{num}{reset}"
        print_board(board)
        return
    else:
        int_board[row][col] = num
        board[row][col] = f"{red}{num}{reset}"
        print_board(board)
        return


def delete_input(board, row, col, int_board: int):
    global num_deletes
    board[row][col] = "."
    int_board[row][col] = 0
    num_deletes += 1
    print_board(board)


def is_board_full(board):
    for row in board:
        for item in row:
            if item == ".":
                return False
            elif str(item).startswith("\x1b[31m"):
                return False
    return True


def print_time(elapse):
    minutes = elapse//60
    remaining_seconds = elapse % 60
    if minutes <= 1 and remaining_seconds > 1:
        print(f"You have finished it in {int(minutes)} minute and {int(remaining_seconds)} seconds")
    elif minutes > 1 and remaining_seconds <= 1:
        print(f"You have finished it in {int(minutes)} minutes and {int(remaining_seconds)} second")
    else:
        print(f"You have finished it in {int(minutes)} minutes and {int(remaining_seconds)} seconds")


def calculate_score(elapse, diff):
    global num_deletes
    time_score = elapse / 10
    num_deletes *= 3
    if diff == 15:
        dif = -2.5
        scores = 100 + ((time_score * dif) - num_deletes)
    elif diff == 30:
        dif = -2
        scores = 100 + ((time_score * dif) - num_deletes)
    elif diff == 60:
        scores = 100 - (time_score + num_deletes)
    elif diff == 3:
        dif = -10
        scores = 100 + ((time_score * dif) - num_deletes)

    if scores <= 0:
        print(f"Score: 0")
    else:
        print(f"Score: {int(scores)}\n")
    

def exit_or_again():
    global num_deletes
    while True:
        a = input(reset + "Do you want to exit or play again?" + reset)
        if a == "exit":
            print("Thank You For Playing")
            sleep(2)
            print("\033[H\033[J", end="") 
            exit()
        elif a == "play again" or a == "play" or a == "again":
            num_deletes = 0
            return


while run:
    loading = "loading"
    for _ in range(10):
        simulate_loading()
        if _ == 5:
            loading = "loading"
    print_welcome()
    play()
