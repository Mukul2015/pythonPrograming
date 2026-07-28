employee = {
    "Manager":"Stephen",
    "QA":"Mostak",
    "DEV":["Rakib","Emarat","jon"],
    "Year":2026
    } 
for x in employee:
  print(x)                     #print only keys

for x in employee:
 print(employee[x])            #['Rakib', 'Emarat', 'jon']

for x in employee.values():
 print(x)                      #print only values

for x in employee.keys():
 print(x)                      #print only keys

for x, y in employee.items():
 print(x, y)                   #print only keys and value both

 thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
mydict = thisdict.copy()
#mydict = dict(thisdict)
print(mydict)

################################
child1 = {
  "name" : "Emil",
  "year" : 2004
}
child2 = {
  "name" : "Tobias",
  "year" : 2007
}
child3 = {
  "name" : "Linus",
  "year" : 2011
}
myfamily = {
  "child1" : child1,
  "child2" : child2,
  "child3" : child3
}
print(myfamily)                      #'child1': {'name': 'Emil', 'year': 2004}, 'child2': {'name': 'Tobias', 'year': 2007}, 'child3': {'name': 'Linus', 'year': 2011}}

print(myfamily["child2"]["name"])    #Tobias