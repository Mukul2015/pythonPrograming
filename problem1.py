"""
Delete duplicate elements from a list useing set
"""
numbers = [1, 1, 2, 3, 4, 1, 1]

numbers = list(set(numbers))
print(numbers)                         # [1, 2, 3, 4]

print("########################")
numbers = range(5, 0, -1)

# convert to list and print it
print(list(numbers))                   # [5, 4, 3, 2, 1]

print("########################")
#Get the Largest Item

numbers = [10, 45, 61, -6]
largest = numbers[0]

for number in numbers:
    if largest < number:
        largest =  number

print(f"largest: {largest}")

print("########################")
# largest Number using Max() function
numbers = [10, 45, 61, -6]             # 61

largest = max(numbers)

print(f"largest: {largest}")           # 61


