def create_board():
    return [[" " for _ in range(3)] for _ in range(3)]


def print_board(board):
    print("\n")
    for i in range(3):
        print(" | ".join(board[i]))
        if i < 2:
            print("--+---+--")
    print("\n")


def check_winner(board, player):
    for i in range(3):
        if board[i][0] == board[i][1] == board[i][2] == player:
            return True
        if board[0][i] == board[1][i] == board[2][i] == player:
            return True

    if board[0][0] == board[1][1] == board[2][2] == player:
        return True
    if board[0][2] == board[1][1] == board[2][0] == player:
        return True

    return False


def is_draw(board):
    for row in board:
        for cell in row:
            if cell == " ":
                return False
    return True


def tic_tac_toe():
    board = create_board()
    current_player = "X"

    while True:
        print_board(board)
        print("Player", current_player, "turn")

        row = int(input("Enter row (0-2): "))
        col = int(input("Enter column (0-2): "))

        if board[row][col] != " ":
            print("Cell already filled. Try again.")
            continue

        board[row][col] = current_player

        if check_winner(board, current_player):
            print_board(board)
            print("Player", current_player, "wins!")
            choice = input("Play again? (y/n): ")
            if choice.lower() == "y":
                board = create_board()
                current_player = "X"
                continue
            else:
                break

        if is_draw(board):
            print_board(board)
            print("It's a draw!")
            choice = input("Play again? (y/n): ")
            if choice.lower() == "y":
                board = create_board()
                current_player = "X"
                continue
            else:
                break

        current_player = "O" if current_player == "X" else "X"


tic_tac_toe()
