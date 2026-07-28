# Replace ___ with your code

# run a while loop that is always True
while(True):
    # take integer input for number 
    number = int (input("Enter a Number : "))
    # check if user input is less than 0. If yes, skip the number
    if (number < 0):
        continue
    elif(number == 0):
        break
    print(number)