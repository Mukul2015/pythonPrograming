def my_function(fname, lname):
  print(fname + " " + lname)

my_function("Emil", "Refsnes")

print("#########################")
def my_function(x, y):
  return x + y

result = my_function(5, 3)
print(result)

print("#########################")
def my_function(country = "Norway"):
  print("I am from", country)

my_function("Sweden")
my_function("India")
my_function()
my_function("Brazil")

print("#########################")
def my_function(fruits):
  for fruit in fruits:
    print(fruit)

my_fruits = ["apple", "banana", "cherry"]
my_function(my_fruits)

print("#########################")
def my_function(person):
  print("Name:", person["name"])
  print("Age:", person["age"])

my_person = {"name": "Emil", "age": 25}
my_function(my_person)

print("#########################")
def my_function():
  return ["apple", "banana", "cherry"]

fruits = my_function()
print(fruits[0])
print(fruits[1])
print(fruits[2])

print("#########################")
def my_function():
  return (10, 20)

x, y = my_function()
print("x:", x)
print("y:", y)

print("#########################")
def my_function(a, b, /, *, c, d):
  return a + b + c + d

result = my_function(5, 10, c = 15, d = 20)
print(result)
