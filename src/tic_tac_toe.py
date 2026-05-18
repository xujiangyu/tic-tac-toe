# Python implementation of Tic-Tac-Toe game

def print_board(board):
    print("\n")
    for row in board:
        print(" | ".join(row))
        print("-" * 5)

def check_winner(board):
    # Check rows and columns
    for i in range(3):
        if board[i][0] == board[i][1] == board[i][2] != "_":
            return board[i][0]
        if board[0][i] == board[1][i] == board[2][i] != "_":
            return board[0][i]

    # Check diagonals
    if board[0][0] == board[1][1] == board[2][2] != "_":
        return board[0][0]
    if board[0][2] == board[1][1] == board[2][0] != "_":
        return board[0][2]

    return None

def is_full(board):
    for row in board:
        if "_" in row:
            return False
    return True

def tic_tac_toe():
    board = [["_" for _ in range(3)] for _ in range(3)]
    players = ["X", "O"]
    turn = 0

    print("Welcome to Tic-Tac-Toe!")
    while True:
        print_board(board)
        current_player = players[turn % 2]
        print(f"{current_player}'s turn.")

        # Get user input
        while True:
            try:
                row = int(input("Enter row (0-2): "))
                col = int(input("Enter column (0-2): "))
                if board[row][col] == "_":
                    board[row][col] = current_player
                    break
                else:
                    print("Cell already taken, choose another.")
            except (ValueError, IndexError):
                print("Invalid input. Please enter numbers between 0 and 2.")

        # Check for winner
        winner = check_winner(board)
        if winner:
            print_board(board)
            print(f"{winner} wins the game!")
            break

        # Check for draw
        if is_full(board):
            print_board(board)
            print("The game is a draw!")
            break

        turn += 1

if __name__ == "__main__":
    tic_tac_toe()