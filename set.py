"""
Set not allow any duplicate elements.
"""
mySet = {88,77,1,1,99,2,4,True,"apple"}
print(mySet)                                #{1, 2, 99, 4, 88, 77, 'apple'}

print("#################")
mySet.add(777)
print(mySet)                                #{1, 2, 99, 4, 88, 777, 77,'apple'}
print(len(mySet))                           #8

print("#################")
mySet.pop()
print("pop:" ,mySet)                                #{2, 99, 4, 88, 777, 77} # Delete first element from the list

print("#################")
mySet.remove(99)
print("remove:",mySet)                                #{2, 4, 88, 777, 77}

print("#################")
mySet.discard(777)
print("discard:",mySet)                                #{2, 4, 88, 777, 77}

print("#################")
## what is the difference between pop,remove,discard.

number={90,80,70,60,50,40,30,20}
print(number)                               #{70, 40, 80, 50, 20, 90, 60, 30}

print("#################")
newNumber=number.copy()
print(newNumber)                            #{70, 40, 80, 50, 20, 90, 60, 30}

print("#################")
number.clear()
print(number)                               #set()

set1= set(["jamal",12.8,1,2,3,4])
print(set1)                                 #{1, 2, 3, 4, 12.8, 'jamal'}

set2 = set(("jamal",12.8,"kamal",2,999,4))
print(set2)                                 #{2, 4, 'kamal', 999, 12.8, 'jamal'}

print("#################")
thisset = {"apple", "banana", "cherry"}
print("banana" in thisset)                  #True
print("banana" not in thisset)              #False
print("mango" in thisset)                   #False

print("#################")
thisset.add("orange")
print(thisset)                              #{"apple", "banana", "cherry","orange"}

mylist = ["kiwi", "orange"]
thisset.update(mylist)
print(thisset)                              #{'kiwi', 'orange', 'apple', 'cherry', 'banana'}

#Note: If the item to remove does not exist, remove() will raise an error.
thisset.remove("banana")
print(thisset)                              #{'kiwi', 'cherry', 'apple', 'orange'}

#Note: If the item to remove does not exist, discard() will NOT raise an error.
thisset.discard("apple")
print(thisset)                              #{'kiwi', 'orange', 'cherry'}

thisset1 = {"apple", "banana", "cherry"}
x = thisset1.pop()
print(x)                                    #apple
print(thisset1)                             #{'banana', 'cherry'}

thisset1.clear()
print(thisset)                              #set()

# Delete this set:
# del thisset
# print(thisset)

print("#################")
domestic_animals = {'dog', 'cat', 'elephant'}
wild_animals = {'lion', 'tiger', 'elephant'}

# union of sets
animals = domestic_animals | wild_animals
print(animals)                               # {'dog', 'tiger', 'elephant', 'lion', 'cat'}

print("#################")
domestic_animals = {'dog', 'cat', 'elephant'}
wild_animals = {'lion', 'tiger', 'elephant'}

# intersection of sets
animals = domestic_animals & wild_animals
print(animals)                               # {'elephant'}

print("#################")
# convert list to set
result = set([1, 2, 3])
print(result) # {1, 2, 3}

# convert string to set
result = set("abca")
print(result) # {'a', 'b', 'c'}

# convert tuple to set
result = set((1, 2, 3, 2, 3))
print(result) # {1, 2, 3}

# convert dictionary to set
result = set({2: 4, 10: 20}) # {2, 10}
print(result)
