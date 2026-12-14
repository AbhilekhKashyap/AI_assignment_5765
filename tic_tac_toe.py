# Tic-Tac-Toe: Human (X) vs Computer (O)
# Computer uses the Minimax algorithm.

board = [" "] * 9


def show_board():
    print()
    for row in range(3):
        print(" " + " | ".join(board[row * 3:row * 3 + 3]))
        if row < 2:
            print("---+---+---")
    print()


def winner(player):
    wins = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)
    ]

    for a, b, c in wins:
        if board[a] == board[b] == board[c] == player:
            return True
    return False


def minimax(is_computer):
    if winner("O"):
        return 1
    if winner("X"):
        return -1
    if " " not in board:
        return 0

    if is_computer:
        best_score = -2
        for i in range(9):
            if board[i] == " ":
                board[i] = "O"
                score = minimax(False)
                board[i] = " "
                best_score = max(best_score, score)
        return best_score
    else:
        best_score = 2
        for i in range(9):
            if board[i] == " ":
                board[i] = "X"
                score = minimax(True)
                board[i] = " "
                best_score = min(best_score, score)
        return best_score


def computer_move():
    best_score = -2
    best_move = None

    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax(False)
            board[i] = " "

            if score > best_score:
                best_score = score
                best_move = i

    board[best_move] = "O"


print("Tic-Tac-Toe")
print("You are X. Computer is O.")
print("Choose a position from 1 to 9, as shown below:")
print("1 | 2 | 3")
print("--+---+--")
print("4 | 5 | 6")
print("--+---+--")
print("7 | 8 | 9")

while True:
    show_board()

    try:
        move = int(input("Enter your position (1-9): ")) - 1
    except ValueError:
        print("Please enter a number.")
        continue

    if move < 0 or move > 8 or board[move] != " ":
        print("Invalid position. Try again.")
        continue

    board[move] = "X"

    if winner("X"):
        show_board()
        print("You win!")
        break

    if " " not in board:
        show_board()
        print("It's a draw!")
        break

    computer_move()

    if winner("O"):
        show_board()
        print("Computer wins!")
        break

    if " " not in board:
        show_board()
        print("It's a draw!")
        break
