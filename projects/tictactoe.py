def create():
    return [[" " for _ in range(3)] for _ in range(3)]
def prt(b):
    print("\n")
    for i in range(3):
        print(" | ".join(b[i]))
        if i < 2:
            print("--+---+--")
    print("\n")
def check_winner(b, p):
    for i in range(3):
        if b[i][0] == b[i][1] == b[i][2] == p:
            return True
        if b[0][i] == b[1][i] == b[2][i] == p:
            return True
    if b[0][0] == b[1][1] == b[2][2] == p:
        return True
    if b[0][2] == b[1][1] == b[2][0] == p:
        return True
    return False
def is_draw(b):
    for row in b:
        for cell in row:
            if cell == " ":
                return False
    return True
def tic_tac_toe():
    b = create()
    current_p = "X"
    while True:
        prt(b)
        print("p", current_p, "turn")
        row = int(input("Enter row (0-2): "))
        col = int(input("Enter column (0-2): "))
        if b[row][col] != " ":
            print("Cell already filled. Try again.")
            continue
        b[row][col] = current_p
        if check_winner(b, current_p):
            prt(b)
            print("p", current_p, "wins!")
            choice = input("Play again? (y/n): ")
            if choice.lower() == "y":
                b = create()
                current_p = "X"
                continue
            else:
                break
        if is_draw(b):
            prt(b)
            print("It's a draw!")
            choice = input("Play again? (y/n): ")
            if choice.lower() == "y":
                b = create()
                current_p = "X"
                continue
            else:
                break
        current_p = "O" if current_p == "X" else "X"
tic_tac_toe()
