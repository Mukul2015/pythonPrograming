employee = {
    "Manager":"Stephen",
    "QA":"Mostak",
    "DEV":["Rakib","Emarat","jon"],
    "Year":2026
    } 

print(employee)                                    #{'Manager': 'Stephen', 'QA': 'Mostak', 'DEV': ['Rakib', 'Emarat', 'jon'], 'Year': 2026}
print(len(employee))                               #4
print(employee["QA"])                              #Mostak
print(employee.get("Manager"))                     #Stephen
print(employee['DEV'][1])                          #Emarat

print("*********************************")
employee1 ={"Manager":"Stephen","QA":"Mostak","DEV":{"Frontend":"Rakib","Backend":"Emarat"},"Year":2026}

print(employee1.get("DEV").get("Frontend"))        #Rakib
print(employee1['DEV']['Frontend'])                #Rakib

employee1["ScrumMaster"]="Jhon"
print(employee1)                                   #Add item in the list

employee1.pop("QA")
print(employee)                                    #elemnate specific item from the list

employee1.popitem()
print(employee1)                                   #elemnate last item from the list

print(employee1.keys())                            #(['Manager', 'DEV', 'Year'])

print(employee1.values())                          #(['Stephen', {'Frontend': 'Rakib', 'Backend': 'Emarat'}, 2026])

print(employee1.items())                           #([('Manager', 'Stephen'), ('DEV', {'Frontend': 'Rakib', 'Backend': 'Emarat'}), ('Year', 2026)])
print("*********************************")
"""
 To delete the dictionary
 del employee
 print(employee)
"""
### 2ways to create a dictionaries 1.key and value 2.list
emp=dict(QA ="jaman", Dev="Monir")
print(emp)                                                #{'QA': 'jaman', 'Dev': 'Monir'}

newEmp = dict[(1,"java"),(2,"python"),(3,"javaScript")]
print(newEmp)                                             #dict[(1, 'java'), (2, 'python'), (3, 'javaScript')]

thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
if "model" in thisdict:
  print("Yes, 'model' is one of the keys in the thisdict dictionary")

  #Yes, 'model' is one of the keys in the thisdict dictionary
thisdict.update({"year": 2020})
print(thisdict)                                                 #{'brand': 'Ford', 'model': 'Mustang', 'year': 2020}

del thisdict["model"]
print(thisdict)                                                 #{'brand': 'Ford', 'year': 2020}

print("*********************************")
# convert to dictionary
coordinate = dict([('x', 5), ('y', -5)])
print(coordinate)   # {'x': 5, 'y': -5}

# convert to dictionary
coordinate = dict(x = 5, y = -5)
print(coordinate)   # {'x': 5, 'y': -5}