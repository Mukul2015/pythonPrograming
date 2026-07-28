
total_friends = int(input("Number of Friends : "))

bill = int(input("Enter Bill:"))

tax = 20/100
after_tax = tax * bill
print("After tax: ",after_tax)

totalBill = bill + after_tax
print("net Bill :",totalBill)
split_amount = totalBill / total_friends

print("Splitrd Amount: ",split_amount)