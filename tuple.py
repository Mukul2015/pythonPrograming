""""
1.Tuple is emutable. we can not insert value in any index.
2.we can convert Tuple ==> to 1.list and 2.set
3.its allow duplicate value.

Lists are mutable; meaning we can add, change and delete items of a list. However, 
tuples are immutable; once a tuple is created, we cannot change its items.
"""
tup =(1,2,3,4,5,1,2,1,'QA',True)
print(tup)                           #(1, 2, 3, 4, 5, 1, 2, 1, 'QA', True)
print(tup[1])                        #2
print(tup[-2])                       #QA
print(tup[2:5])                      #(3, 4, 5)
print(tup.count(1))                  #4
print(tup.index("QA"))               #8

"""
'Add' or 'remove' elements from Tuple we need to convert Tuple to ==> list 
After that we convert it list to ==> tuple again
"""
#Add element
thistuple = ("apple", "banana", "cherry")
y = list(thistuple)
y.append("orange")
thistuple = tuple(y)
print(thistuple)                     #('apple', 'banana', 'cherry', 'orange')

print("*********************************")
#Remove element
tup1 = ("kamal", "jamal", "hossan")
y = list(tup1)
y.remove("hossan")
tup1 = tuple(y)
print(tup1)                          #('kamal', 'jamal')

tuple = ("apple", "banana", "cherry")
y = ("orange",)
tuple += y
print(tuple)                          #('apple', 'banana', 'cherry', 'orange')

#Delete a tuple
tuple = ("apple", "banana", "cherry")
del tuple
print(tuple) #this will raise an error because the tuple no longer exists

#Unpack tuple
fruits = ("apple", "banana", "cherry")
(green, yellow, red) = fruits
print(green)                          #apple
print(yellow)                         #banana
print(red)                            #cherry

#Unpack and make a group.
fruits1 = ("apple", "banana", "cherry", "strawberry", "raspberry")
(green, yellow, *red) = fruits1
print(green)                          #apple
print(yellow)                         #banana
print(red)                            #['cherry', 'strawberry', 'raspberry']

tuple1 = ("a", "b" , "c")
tuple2 = (1, 2, 3)
tuple3 = tuple1 + tuple2
print(tuple3)                         #('a', 'b', 'c', 1, 2, 3)

fruits2 = ("apple","banana","cherry")   
mytuple = fruits2 * 2
print(mytuple)                        #('apple', 'banana', 'cherry', 'apple', 'banana', 'cherry')

print("*********************************")
# convert list to tuple
result = tuple([1, 2, 3])   # (1, 2, 3)
print(result)

# convert string to tuple
result = tuple("Hello")   # ('H', 'e', 'l', 'l', 'o')
print(result)

# convert dictionary to tuple
# dictionary's keys will be tuple's items
result = tuple({2: 4, 10: 20})   # (2, 10)
print(result)

# convert set to tuple
result = tuple({1, 2, 3})   # (1, 2, 3)
print(result)