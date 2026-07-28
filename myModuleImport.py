
"""
Need to import class or method from other class
"""
import sys
import myModule
from myModule import person1

myModule.greeting("Jonathan")              # Hello, Jonathan
print (person1["age"])                     # 36

print("########################") 
sys.setrecursionlimit(2000)
print(sys.getrecursionlimit())             # 2000