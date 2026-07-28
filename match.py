Cgpa = 80
match Cgpa:
 case 90:
   print("Grade A+")
 case 80:
   print("Grade A")   
 case 70:
   print("Grade B")
 case 60:
   print("Grade c")
 case _:
   print("you have to participate in exam again")


month = 3
day = 2
match day:
  case 1|2|3|4|5 if month == 3:
    print("A weekday in March")
  case 1|2|3|4|5 if month == 4:
    print("A weekday in April")
  case 1|2|3|4|5 if month == 5:
    print("A weekday in May") 
  case _:
    print("No match")  