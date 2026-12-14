# N-Queens using Backtracking

def print_board(board, n):
    for row in range(n):
        for col in range(n):
            print("Q" if board[row] == col else ".", end=" ")
        print()


def is_safe(board, row, col):
    for previous_row in range(row):
        previous_col = board[previous_row]

        # Same column
        if previous_col == col:
            return False

        # Same diagonal
        if abs(previous_col - col) == abs(previous_row - row):
            return False

    return True


def solve_n_queens(board, row, n):
    if row == n:
        return True

    for col in range(n):
        if is_safe(board, row, col):
            board[row] = col

            if solve_n_queens(board, row + 1, n):
                return True

            board[row] = -1

    return False


n = int(input("Enter number of queens: "))
board = [-1] * n

if solve_n_queens(board, 0, n):
    print("\nOne solution:")
    print_board(board, n)
else:
    print("No solution exists.")
