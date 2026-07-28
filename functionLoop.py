def my_function(*kids):
  print("The youngest child is " + kids[2])

my_function("Emil", "Tobias", "Linus")

print("#####################")
def my_function(greeting, *names):
  for name in names:
    print(greeting, name)

my_function("Hello", "Emil", "Tobias", "Linus")

print("#####################")
def number(*num):
  total =0
  for newNam in num:
    total = total + newNam
  print("total: ",total)

number(1,2,3,4,5)
number(10,20,30,40,50)
number(4,8,12,16)

print("#####################")
def my_function(*numbers):
  if len(numbers) == 0:
    return None
  max_num = numbers[0]
  for num in numbers:
    if num > max_num:
      max_num = num
  return max_num

print(my_function(3, 7, 2, 9, 15))

print("#####################")
# Using * to unpack a list into arguments:
# * used in list
def my_function(a, b, c):
  return a + b + c

numbers = [1, 2, 3]
result = my_function(*numbers) # Same as: my_function(1, 2, 3)
print(result)

print("#####################")
# Using ** to unpack a dictionary into keyword arguments:
# ** used in dictionary like 'key' and 'value' pairs.
def my_function(fname, lname):
  print("Hello", fname, lname)

person = {"fname": "Emil", "lname": "Refsnes"}
my_function(**person) # Same as: my_function(fname="Emil", lname="Refsnes")

print("#####################")
def my_function(username, **details):
  print("Username:", username)
  print("Additional details:")
  for key, value in details.items():
    print("  ", key + ":", value)

my_function("emil123", age = 25, city = "Oslo", hobby = "coding")

print("#####################")
#Using **kwargs to accept any number of keyword arguments:
def my_function(**myvar):
  #print("Type:", type(myvar))
  print("Name:", myvar["name"])
  print("Age:", myvar["age"])
  print("All data:", myvar)

my_function(name = "Tobias", age = 30, city = "Bergen")

print("#####################")
# factorial
def compute_factorial(n):
    factorial = 1
    for i in range(1,n+1):
        factorial = factorial * i
    return factorial

number = int(input("Enter a positive integer: "))

total = compute_factorial(number)
print(total)