import random as rand
import time as tt

exit = ""

turn = 0

# while (exit != "yes"):
#     print(f"The game has been going for {turn} turns\n")
#     turn += 1
#     exit = input(f"Do you wish to Exit? ")

#     if(exit == "yes"):
#         print("")

# print("EXITING")
tt.sleep(0.5)

rows, cols = (5, 5)
array = [[0 for i in range(cols)] for j in range(rows)]
print (array)
array[0][0] = 5
array[3][4] = 3
array[2][2] = 'n'
print (array)
for x in range (rows):
    print(array[x])

