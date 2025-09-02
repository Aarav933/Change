itemprice = float(input("Enter the price of the item: "))
amountpaid = float(input("Enter the amount paid: "))
change = amountpaid - itemprice
if change < 0:
    print("Not enough money. You still owe", -change)
else:
    print("Your change is:", change)
