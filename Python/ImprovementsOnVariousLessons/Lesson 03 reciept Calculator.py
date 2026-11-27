userName = input(" Hi, please enter your name! \n")
title = input ("How about your title? (Mr/Ms/Mrs) \n")
print ("Hi,", title, userName, "Welcome to this app")

item_1 = int(input("First Item please"))
item_2 = int(input("Second Item please"))
item_3 = int(input("Third Item please"))

total_sum = item_1 + item_2 +  item_3
total_with_tax = total_sum * 1.05
app_discounted = total_with_tax * 0.8
print ("Total Sum is:", total_sum)
print ("Total with tax:", round(total_with_tax,2))
print ("Total after App Discount:", round(app_discounted, 2))

voucher = int(input("If you have a voucher, please input the amount: \n"))
after_voucher = app_discounted - voucher
print("Your final amount payable is: ", after_voucher)

print ("The amount saved after using the app is: ", round(total_with_tax - app_discounted, 2))

print ("Have a good day,", title, userName)