list = ["apple", "banana", "cherry"]
for x in list:
  print(x)

print("#################")
#Print all items by referring to their index number
thislist = ["apple", "banana", "cherry"]
for i in range(len(thislist)):
  print(thislist[i])

print("#################")
# using a while loop to go through all the index numbers
thislist1 = ["apple", "banana", "cherry"]
i = 0
while i < len(thislist1):
  print(thislist1[i])
  i = i + 1

print("#################")
#A short hand for loop that will print all items in a list:
thislist = ["apple", "banana", "cherry"]
[print(x) for x in thislist]