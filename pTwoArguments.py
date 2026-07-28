num1 = int(input("Enter 1 Number : "))
num2 = int(input("Enter 2 Number : "))

def my_function(number1,number2):
    if (number1 == number2):
        return True
    else:
        return False

result =my_function(num1,num2)  

print(result)
print(my_function(num1,num2))