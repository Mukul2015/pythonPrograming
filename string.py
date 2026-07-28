name= "mukul";
user ='kamal is a "programer"';
print("kamal" in user)                    #True
print("kamal" not in user)                #False
number = 64;
print(name);                              #64
print(number);                            #mukul
print(user)                               #kamal is a "programer"

sent="I love Python"
print(len(sent))                          #13
print(sent[7])                            #P
print(sent[-1])                           #n
print(sent.index('P'))                    #7
print(sent.replace('P','J'))              #I love Jython
print(sent.split('P'))                    #['I love ', 'ython']
print(sent.split(" "))                    #['I', 'love', 'Python']
print(sent.upper())                       #I LOVE PYTHON
print(sent.lower())                       #i love python
print("***********************")
print(sent.title())                       #I Love Python
print(sent.isupper())                     #False
print(sent.islower())                     #False
#print(sent.count("P"))

myLang = "I know {} {} {}".format("Python","Java","JS");
print(myLang)                               #I know Python Java JS

myName = "I know {js} {j} {p}".format(p="Python",j="Java",js="JS");
print(myName)                               #I know JS Java Python

age = 39
myname = "mdMonirul"
print(myname[2:])                           #Monirul
print(myname[2:5])                          #Mon
print(myname[-5:-2])                        #nir
print("My name is {myname}")                #My name is {myname}
print(f"My name is {myname}, i am {age}")   #My name is mdMonirul

a = "  Hello, World "
print(a.strip())                            #Hello, World # same like trim() in java
