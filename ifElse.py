number = 15
if number > 0:
  print("The number is positive")

print("###################")
a1 = 33
b1 = 33
if b1 > a1:
  print("b is greater than a")
elif a1 == b1:
  print("a and b are equal")

print("###################")
score = 75
if score >= 90:
  print("Grade: A")
elif score >= 80:
  print("Grade: B")
elif score >= 70:
  print("Grade: C")
elif score >= 60:
  print("Grade: D")

print("###################")
a = 200
b = 33
if b > a:
  print("b is greater than a")
elif a == b:
  print("a and b are equal")
else:
  print("a is greater than b")

print("###################")
Aa = 5
Ab = 2
if Aa > Ab: print("a is greater than Aa")

aB = 2
bB = 330
print("A") if aB > bB else print("bB")

a2 = 330
b2 = 330
print("A") if a2 > b2 else  print("B") if a2 == b2 else print("Not match")
#print("A") if a2 == b2 else print("B") if a2 > b2 else print("=") 


x = 15
y = 20
max_value = x if x > y else y
print("Maximum value:", max_value)                  #Maximum value: 20

print("###################")
age = 25
is_student = False
has_discount_code = True

if (age < 18 or age > 65) and not is_student or has_discount_code:
  print("Discount applies!")                        #Discount applies!

print("###################")
score = 85
if score >= 0 and score <= 100:
  print("Valid score")                              #Valid score
else:
  print("Invalid score")

print("###################")
score = 85
attendance = 90
submitted = True
if score >= 60:
  if attendance >= 80:
    if submitted:
      print("Pass with good standing")
    else:
      print("Pass but missing assignment")
  else:
    print("Pass but low attendance")
else:
  print("Fail")

print("###################")
score1 = 92
extra_credit = 5
if score1 >= 90:
  if extra_credit > 0:
    print("A+ grade")
  else:
    print("A grade")
elif score1 >= 80:
  print("B grade")
else:
  print("C grade or below")

print("###################")
age = 25
has_license = True

if age >= 18:
  if has_license:
    print("You can drive")
  else:
    print("You need a license")
else:
  print("You are too young to drive")

# print("###################")

num1 = int(input("Enter a Number : "))

if(num1 > 0 and num1 % 2 == 0):
  print("Positive and even Number")

elif(num1 > 0 and num1 % 2 != 0): 
  print("Positive and odd Number")

elif(num1 < 0 and num1 % 2 != 0): 
  print("Nagative and odd Number")

else:
  print("Nagative even Number") 

# print("###################")
number = 9
for i in range(1, 6):
    product = number * i
    print(f"{number} * {i} = {product}") 

# print("###################")
while True:
 num = int(input("Enter a number: "))
 
 if num <= 1 or num > 100: 
  break
print(num)   
