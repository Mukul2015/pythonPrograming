cars = ["Ford", "Volvo", "BMW"]

print(cars)                          #["Ford", "Volvo", "BMW"]
print(cars[0])                       # Ford

cars[0]= "Toyota"
print(cars)                          #['Toyota', 'Volvo', 'BMW']
print(len(cars))                     # 3

for x in cars:
  print(x)
#Toyota
#Volvo
#BMW

cars.append("Honda")
print(cars)                          #['Toyota', 'Volvo', 'BMW', 'Honda']

cars.pop(1)
print(cars)                          #['Toyota', 'BMW', 'Honda']

cars.remove("BMW")
print(cars)                          #['Toyota', 'Honda']

fruits = ['apple', 'banana', 'cherry']
fruits.reverse()
print(fruits)                         #['cherry', 'banana', 'apple']

fruits.sort()
print(fruits)                         #['apple', 'banana', 'cherry']

fruits1 = ['mango', 'banana', 'apple']
points1 = (1, 4, 5, 9)
fruits1.extend(points1)
print(fruits1)                          #['mango', 'banana', 'apple', 1, 4, 5, 9]

x = fruits1.count("apple")
print(x)                                # 1


