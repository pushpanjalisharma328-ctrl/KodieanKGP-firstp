import random

# 1. Create an empty board
board = [
    ["", "", ""],
    ["", "", ""],
    ["", "", ""]
]


# 2. Function to display the board
def print_board():
    print()

    for i in range(3):
        print(" | ".join(board[i]))

        if i < 2:
            print("---------")

    print()


# 3. Function to check the winner
def check_winner():

    # Check rows
    for row in board:
        if row[0] == row[1] == row[2] != "":
            return row[0]

    # Check columns
    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col] != "":
            return board[0][col]

    # Check first diagonal
    if board[0][0] == board[1][1] == board[2][2] != "":
        return board[0][0]

    # Check second diagonal
    if board[0][2] == board[1][1] == board[2][0] != "":
        return board[0][2]

    return None


# 4. Function to check draw
def is_draw():

    for row in board:
        for cell in row:
            if cell == "":
                return False

    return True


# 5. Main game
print("Welcome to Tic-Tac-Toe!")
print("You are X and the computer is O.")

while True:

    # Display board
    print_board()

    # 6. Player's turn
    try:
        row = int(input("Enter row (1-3): ")) - 1
        col = int(input("Enter column (1-3): ")) - 1

    except ValueError:
        print("Please enter a valid number.")
        continue

    # Check valid position
    if row not in range(3) or col not in range(3):
        print("Invalid position! Try again.")
        continue

    # Check whether cell is empty
    if board[row][col] != "":
        print("This cell is already occupied!")
        continue

    # Place player's X
    board[row][col] = "X"

    # Check whether player wins
    if check_winner() == "X":
        print_board()
        print("Congratulations! You win!")
        break

    # Check draw
    if is_draw():
        print_board()
        print("It's a draw!")
        break

    # 7. Computer's turn
    empty_cells = []

    for r in range(3):
        for c in range(3):

            if board[r][c] == "":
                empty_cells.append((r, c))

    # Select random empty cell
    if empty_cells:

        computer_move = random.choice(empty_cells)

        r, c = computer_move

        board[r][c] = "O"

        print("Computer played O.")

    # Check whether computer wins
    if check_winner() == "O":
        print_board()
        print("Computer wins!")
        break

    # Check draw
    if is_draw():
        print_board()
        print("It's a draw!")
        break


# 8. End of game
print("Game Over!")