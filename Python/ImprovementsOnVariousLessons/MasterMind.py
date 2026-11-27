import random as rand

Digit0 = rand.randint(0,9)
Digit1 = rand.randint(0,9)
Digit2 = rand.randint(0,9)
Digit3 = rand.randint(0,9)

guesses = 10
print ("Welcome to Mastermind! a 4 digit number has been generated. ")
while (guesses > 0):
    guessResponse = ""
    digit0Result=""
    digit1Result=""
    digit2Result=""
    digit3Result=""
    
    print (f"Please guess a 4 digit number. You have {guesses} guesses left.")
    userGuess = input("Enter your guess here: ")

    # print(f"IsNumeric: {userGuess.isnumeric()}")
    # print(f"isDigit: {userGuess.isdigit()}")
    # print(f"Count: {len(userGuess)}")

    if (userGuess.isnumeric() and len(userGuess) == 4 ):
        # print(userGuess[0])
        # print(userGuess[1])
        # print(userGuess[2])
        # print(userGuess[3])
        if (int(userGuess[0]) == Digit0 ):
            guessResponse = guessResponse + "T"
        else: 
            guessResponse = guessResponse + "F"

        if (int(userGuess[1]) == Digit1 ):
            guessResponse = guessResponse + "T"
        else: 
            guessResponse = guessResponse + "F"

        if (int(userGuess[2]) == Digit2 ):
            guessResponse = guessResponse + "T"
        else: 
            guessResponse = guessResponse + "F"

        if (int(userGuess[3]) == Digit3 ):
            guessResponse = guessResponse + "T"
        else: 
            guessResponse = guessResponse + "F"

        for  guess in userGuess :
            for count in range(0,4):
                


        print (f"The Results of your guess is: {guessResponse} .")

        guesses -= 1
    else: 
        print("Please enter a valid guess")

print(f"You have exceeded 20 guesses! I guess you lose the game. The correct answer was: {Digit0}{Digit1}{Digit2}{Digit3}")