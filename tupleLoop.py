#for loop
tuple = ("apple", "banana", "cherry")
for x in tuple:
  print(x)                       #apple
                                 #banana
                                 #cherry

#index base for loop
thistuple = ("apple", "banana", "cherry")
for i in range(len(thistuple)):
  print(thistuple[i])

#while loop
thistuple = ("apple", "banana", "cherry")
i = 0
while i < len(thistuple):
  print(thistuple[i])
  i = i + 1