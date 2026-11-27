import Battleships_Demo

import random as rand
import time as t

defense = 0
playerHP = 10
mobHP = 0
playerGold = 0

enemy_name = ""

spawn_chance = rand.randint(1,10)

if (spawn_chance == 10):
    enemy_name = "Dragon"
    defense = 10
    mobHP = 30
elif (10 >spawn_chance > 3):
    enemy_name = "Knight"
    defense = rand.randint(5,10)
    mobHP = 15
elif (3 > spawn_chance > 0):
    enemy_name = "Goblin"
    defense = rand.randint(1,5)
    mobHP = 5
else: 
    print ("Something has gone wrong, ERROR")

print(f"Encountered a {enemy_name}!!!\n")

while(mobHP >0 and playerHP > 0):
    atk = rand.randint(2,12)
    print(f"\nPlayer HP: {playerHP}")
    print(f"\nEnemy HP: {mobHP}")
    print(f"\nAttack: {atk}")
    print(f"{enemy_name} defense is {defense}")
    print(f"\nATTACKING")

    if (atk > defense):
        print (f"Attack Succeeded!, {atk - defense} damage dealt!")
        mobHP = mobHP - (atk - defense)
    else:
        print(f"Blocked! You take 1 HP")

if (playerHP <= 0):
    print(f"{enemy_name} won! you are dead")
elif(mobHP <= 0):
    print(f"You won the fight!")
    if(enemy_name == "Goblin"):
        playerGold = playerGold + 500
    elif(enemy_name == "Knight"):
        playerGold = playerGold + 1000
    elif (enemy_name == "Dragon"):
        playerGold = playerGold + 5000
    
    print (f"You have looted some Gold! You now have {playerGold} Gold.")

print("You find a shop!\nThere are some items: \n 1)A Better Sword!\n 2)Better Armour! \nWhich one do you want?")
shopChoice = int( input("1 or 2?") )

if (shopChoice == 1):
    atk = rand.randint(2,12) + 5
elif(shopChoice == 2):
    playerHP = playerHP + 10


spawn_chance = rand.randint(1,10)

if (spawn_chance == 10):
    enemy_name = "Dragon"
    defense = 10
    mobHP = 30
elif (10 >spawn_chance > 3):
    enemy_name = "Knight"
    defense = rand.randint(5,10)
    mobHP = 15
elif (3 > spawn_chance > 0):
    enemy_name = "Goblin"
    defense = rand.randint(1,5)
    mobHP = 5
else: 
    print ("Something has gone wrong, ERROR")

print(f"Encountered a {enemy_name}!!!\n")

while(mobHP >0 and playerHP > 0):
    print(f"\nPlayer HP: {playerHP}")
    print(f"\nEnemy HP: {mobHP}")
    print(f"\nAttack: {atk}")
    print(f"{enemy_name} defense is {defense}")
    print(f"\nATTACKING")

    if (atk > defense):
        print (f"Attack Succeeded!, {atk - defense} damage dealt!")
        mobHP = mobHP - (atk - defense)
    else:
        print(f"Blocked! You take 1 HP")

if (playerHP <= 0):
    print(f"{enemy_name} won! you are dead")
elif(mobHP <= 0):
    print(f"You won the fight!")
    if(enemy_name == "Goblin"):
        playerGold = playerGold + 500
    elif(enemy_name == "Knight"):
        playerGold = playerGold + 1000
    elif (enemy_name == "Dragon"):
        playerGold = playerGold + 5000
    
    print (f"You have looted some Gold! You now have {playerGold} Gold.")

print(    Battleships_Demo.spawnEnemy())