def find_sum(n):
    total = 0

    for i in range(1, n + 1):
        total += i

    return total


number = int(input("Enter a Number: "))

result = find_sum(number)
print(result)