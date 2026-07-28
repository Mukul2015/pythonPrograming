# def greeting(name):
#   print("Hello, " + name)

# person1 = {
#   "name": "John",
#   "age": 36,
#   "country": "Norway"
# }


print("Student Grade Calculator")
num = int(input("Enter the Number of subjects : "))
total =0
for number in range(1,5):

 if(num > 0 or num <= 100):
    num = int(input("Enter the Number of subjects : "))
    total = total + num
print(f"Total Score:  {total}")
   
avarageScore = total / 5  
print(f"Average Score : {avarageScore}")


if(num >= 90 and num <= 100):
    print("Grade: A")
elif(num >= 80 and num < 90):
    print("Grade: B") 
elif(num >= 70 and num< 80 ):
    print("Grade: C")   