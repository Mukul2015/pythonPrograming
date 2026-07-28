"""
Use lambda functions when an anonymous function is required for a short period of time.
Lambda functions are commonly used with built-in functions like map(), filter(), and sorted().

"""
x = lambda a, b : a * b
print(x(5, 6))                        #30

print("#########################")
x = lambda a, b, c : a + b + c
print(x(5, 6, 2))                     #13

print("#########################")
def myfunc(n):
  return lambda a : a * n

mydoubler = myfunc(2)
print(mydoubler(11))                  #22

print("#########################")
def  myNumber(num):
  return lambda a: a * num

totalNumber = myNumber(33)
print(totalNumber(2))                 #66

print("#########################")
numbers = [1, 2, 3, 4, 5]
doubled = list(map(lambda x: x * 2, numbers))
print(doubled)                                             #[2, 4, 6, 8, 10]

print("#########################")
numbers = [1, 2, 3, 4, 5, 6, 7, 8]
odd_numbers = list(filter(lambda x: x % 2 != 0, numbers))
print(odd_numbers)                                         #[1, 3, 5, 7]

print("#########################")
students = [("Emil", 25), ("Tobias", 22), ("Linus", 28)]
sorted_students = sorted(students, key=lambda x: x[1])
print(sorted_students)                                     #[('Tobias', 22), ('Emil', 25), ('Linus', 28)]

print("#########################")
words = ["apple", "pie", "banana", "cherry"]
sorted_words = sorted(words, key=lambda x: len(x))
print(sorted_words)                                       #['pie', 'apple', 'banana', 'cherry']               