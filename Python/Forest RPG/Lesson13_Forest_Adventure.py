print ("Welcome to the mysterious forest Adventure!")
playerName = input("What is your name, Brave Adventurer? ")

print (f"Greetings, {playerName}, Your Adventure Starts Now!!!!")

game_Running = True

while (game_Running):
    
    print("You stand at the edge of a dark, mysterious forest.")
    response = input ("Do you want to ENTER the forest, or TURN BACK? ")
    response = response.lower()
    print(response.find("back"))

    if response.find("enter") >= 0 :
        print ("You gather your courage and step into the forest.")
    elif response.find("back") >= 0:
        print("You have decided to turn back and run away. Coward. ")
        game_Running = False
    else:
        print("Invalid Choice. Please try again.")