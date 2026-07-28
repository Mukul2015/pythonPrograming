numbers = [10, -3, 5, -1, 0, 7, -8, 2]
total = 0
for number in numbers:
    
    if number < 0:
        continue
    if number == 0:
        continue

    total += number
print("Total of positive numbers:", total)

print("########################")
number = int(input("Enter an integer: "))

for item in range(0, number): 
    print(item)

print("########################")
days = ["saturday","sunday","Monday","tuesday","Wednesday","Thursday","Friday"]
for x in days:
 print(x)

print("########################")
fruits = ["apple", "banana", "cherry"]
for x in fruits:
  print(x) 
  if x == "banana":
    break

print("########################")
for x in range(6):
  print(x)

print("########################")  
for x in range(2, 6):
  print(x)

print("########################")
for x in range(2, 20, 3):
  print(x)

print("########################")
adj = ["red", "big", "tasty"]
fruits = ["apple", "banana", "cherry"]

for x in adj:
  for y in fruits:
    print(x, y)

print("########################")
n = int(input("Enter an integer: "))
total = 0
for i in range(1, n+1):
   total = total + i   
print(f"Total = {total}")

print("########################")
n = int(input("Enter an integer: "))
total = 0
for i in range(1, n):
   total = total + i
   #print(f"Total = {total}")
   print(f"Total: {total}")

   """
   In print statement 'f' means f string it help to pass varible
   value other wise it will only print total. 
   """
print("########################")
n = int(input("Enter an integer: "))
for num in range(1,n+1):
    print(num)
    if num == 5:
     break

print("########################")
# in for Loop if condition what value we pass it escape this values.
for i in range(1, 6):
  if i == 3 or i == 4:
        continue
  print(i)              #1 2 5
