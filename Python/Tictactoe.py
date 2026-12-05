

#First, make the tictactoe board
board = [[0 for i in range(3)] for j in range(3)]
print ("Board: \n")
run = 1

while (run == 1):
    for i in range(3):
        print (board[i])

    playermove = input("Please enter X or O: ")
    print(f"Test = {playermove != "X"}")
    print(f"Test = {playermove != "O"}")
    while (playermove != "X" and playermove != "O"):
        # print (playermove)
        playermove = input("Wrong Entry. \nPlease input either \"X\" or \"O\": ")
        # print (playermove)

    print("[1, 2, 3]\n[4, 5, 6]\n[7, 8, 9]")

    playermovelocation = input("Where do you want to input your move? ")

    if (playermovelocation == "1"):
        if (board[0][0] == 0):
            board[0][0] = playermove
        else:
            print("You have input an invalid move. Please try again.\n")
    elif (playermovelocation == "2"):
        if (board[0][1] == 0):
            board[0][1] = playermove
        else:
            print("You have input an invalid move. Please try again.\n")
    elif (playermovelocation == "3"):
        if (board[0][2] == 0):
            board[0][2] = playermove
        else:
            print("You have input an invalid move. Please try again.\n")
    elif (playermovelocation == "4"):
        if (board[1][0] == 0):
            board[1][0] = playermove
        else:
            print("You have input an invalid move. Please try again.\n")
    elif (playermovelocation == "5"):
        if (board[1][1] == 0):
            board[1][1] = playermove
        else:
            print("You have input an invalid move. Please try again.\n")
    elif (playermovelocation == "6"):
        if (board[1][2] == 0):
            board[1][2] = playermove
        else:
            print("You have input an invalid move. Please try again.\n")
    elif (playermovelocation == "7"):
        if (board[2][0] == 0):
            board[2][0] = playermove
        else:
            print("You have input an invalid move. Please try again.\n")
    elif (playermovelocation == "8"):
        if (board[2][1] == 0):
            board[2][1] = playermove
        else:
            print("You have input an invalid move. Please try again.\n")
    elif (playermovelocation == "9"):
        if (board[2][2] == 0):
            board[2][2] = playermove
        else:
            print("You have input an invalid move. Please try again.\n")
    else:
        print("You have entered an invalid input. Please try again.")

    
