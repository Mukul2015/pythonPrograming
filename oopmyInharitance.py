from oopmyclass import Calculator

class childInharite(Calculator):
    num=200

    def getCompleteData(self,num):
        return self.num

obj= childInharite(10,20)  
#print(getCompleteData())
print("Child num:", obj.num)
print("Sum:", obj.sum())

#print("from child class :", obj())
