
player = {1: "o",
            2: "x"}

def printBoard(board):
    for i in range(len(board)):
        line = ""
        for j in range(len(board[0])):
            line += (board[i][j] + " ")
        print(line)
    print("\n")

def play(board, move, player_n):
    row, column = int(move[0]), int(move[1])
    board[row][column] = "o" if player_n == 1 else "x"

def checkBoard(board, players_n):
    win = False
    h = False # whether a row is complete 
    v = False # whether a column is complete
    v_count = 0 # count number of current player's marks in a column 
    d = False #whether a diagonal is complete
    rd_count = 0 # count number of current player's marks for diagonal from top left to bottom right
    ld_count = 0 # count number of current player's marks for diagonal from bottom left to top right
    check = 0 # count number of positions occupied
    for i in range(3):
        if board[i].count(player[players_n]) == 3:
            h = True
        for j in range(3):
            if board[j][i] == player[players_n]:
                v_count += 1
            if i == j and board[i][j] == player[players_n]:
                rd_count += 1
            if i == 2-j and board[i][2-j] == player[players_n]:
                ld_count += 1
            if board[i][j] == player[1] or board[i][j] == player[2]:
                check += 1
        
        if v_count == 3:
            v = True
        elif ld_count == 3 or rd_count == 3:
            d = True
        v_count = 0
        ld_count = 0
        rd_count = 0
    if h or d or v:
        win = True

    if win == True:
        print(f'Player {players_n} has won!')
    if check == 9:
        print("It's a draw!")
        return True
    return win


def userInput(board, players_n):
    valid = False
    while not valid:
        move = input(f"Player {players_n} make your move: ")
        try:
            move.replace(" ", "")
            move = move.split(",")
            if len(move) == 2:
                try:
                    if int(move[0]) < 3 and int(move[1]) < 3:
                        if board[int(move[0])][int(move[1])] == "-":
                            valid = True
                        else:
                            print("Invalid!")
                    else:
                        print("Invalid!")
                except:
                    valid = False
                    print("Invalid!")
        except:
            valid = False
            print("Invalid!")
    print(move)
    return move
    
def playGame():
    game = True
    player_n = 1
    board = [["-","-","-"],
            ["-","-","-"],
            ["-","-","-"]]

    print("Welcome to TicTacToe\n -----------------\n Basic Info:\n- When a player enters a move use the format 'row, column'\n")
    printBoard(board)
    while game:
        move = userInput(board, player_n)
        play(board, move, player_n)
        printBoard(board)
        game = not checkBoard(board, player_n)
        player_n = 1 if player_n == 2 else 2
        
playGame()
