import math

number = int(input("Enter a Number: "))
square_root = math.sqrt(number)

# print(type(square_root))
# print(square_root)
# check_remainder = (number % square_root == 0 )

if(number % square_root == 0):
    print("Perfect Square")
else:
    print("Not a Perfect Square")   