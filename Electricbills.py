kwh = int(input("Please enter the KW hours you used: "))

if kwh <= 1000:
    amount = kwh * 0.07633
else:
    amount = (1000 * 0.07633) + ((kwh - 1000) * 0.09259)

print("The amount you owe is ${:.2f}".format(amount))
