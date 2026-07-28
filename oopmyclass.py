class Calculator:
    num =120

    def __init__(self,a,b):
        self.firstNum =a
        self.secondNum =b
        print("print from constructor")

    def getData(self):
        print("print class value.")

    def sum (self):
        return self.firstNum +  self.secondNum + self.num

    
obj = Calculator(4,5)
obj.getData()

#print(obj.num)       
print(obj.sum())       