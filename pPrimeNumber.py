number = int(input("Enter a Number : "))
def check_prime(num):
    flag = 0
    for x in range(2, num):
        if num % x == 0:
            flag = 1
    if flag == 1:
        print("Not a Prime Number")
    else:
        print("Prime Number")
        
check_prime(number)