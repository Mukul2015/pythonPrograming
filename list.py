""""
1.list allow duplicate elements.
2.A list can contain different data types.
*********************************

Method	Description
append()=== Adds an element at the end of the list
clear()====	Removes all the elements from the list
copy() ====	Returns a copy of the list
count() ===	Returns the number of elements with the specified value
extend()===	Add the elements of a list (or any iterable), to the end of the current list
index() ===	Returns the index of the first element with the specified value
insert()===	Adds an element at the specified position
pop()   ===	Removes the element at the specified position
remove()===	Removes the item with the specified value
reverse()== Reverses the order of the list
sort()  ===	Sorts the list

"""  
list=[10,8.2,70,70,90,"jon",True]
print(list)                               #[10, 8, 70, 90, 'jon', True]
print(len(list))                          # 6
print(list[4])                            #jon
print(list[-1])                           #True
print(list[2:])                           #[70, 90, 'jon', True]
print(list[3:5])                          #[90, 'jon']
print(list.count(70))                     # 1

print("*********************************")
list1=[1,2.1,77,220,"kamal","kamal",55]
list1[0]=333
print(list1)                              #[333, 2, 77, 220, 'kamal', 55]

#Add list
list1.append(999)
print(list1)                              #[333, 2.1, 77, 220, 'kamal', 'kamal', 55, 999]

#To insert a list item at a specified index
list1.insert(2,111)
print(list1)                              #[333, 2.1, 111, 77, 220, 'kamal', 'kamal', 55, 999]

print("*********************************")
list2 =[1.1,2.1,88,220,"kamal","DOW",55]
#if duplicate item then delet only first item also can pass parameter which need to remove
list2.remove("kamal")
print(list2)                              #[1.1, 2.1, 88, 220, 'DOW', 55]

print("*********************************")
list3=list+list1
print(list3)                              #[10, 8, 70, 90, 'jon', True, 333, 2, 111, 77, 220, 'kamal', 55, 999]
#eleminate only last item from the list
list3.pop()
print(list3)                              #[10, 8.2, 70, 90, 'jon', True, 333, 2.1, 111, 77, 220, 'kamal', 55]
print(list3[-5:-2])                       #[77, 220, 'kamal']

print("*********************************")
list4=[88,72,33,44,66,55]
list4.sort()
print(list4)                              #[33, 44, 55, 66, 72, 88]

list4.reverse()
print(list4)                              #[88, 72, 66, 55, 44, 33]

print("*********************************")
myList=[1,4,6,7,["java","python","JS"]]   #[1, 4, 6, 7, ['java', 'python', 'JS']]
print(myList)
print(myList[4][1])                       #python

#Change the second and third value by replacing it with one value
thislist = ["apple", "banana", "cherry", "orange", "kiwi", "mango"]
#Here 1 insert value after 1 index and here 3 means insert value before 3 index
thislist[1:3] = ["blackcurrant", "watermelon"]       

print(thislist)                              #['apple', 'blackcurrant', 'watermelon', 'orange', 'kiwi', 'mango']

#Insert "watermelon" as the third item:
thislist = ["apple", "banana", "cherry"]
thislist.insert(2, "watermelon")
print(thislist)                              #['apple', 'banana', 'watermelon', 'cherry']

#Now 2 list comes togather.
tropical = ["mango", "pineapple", "papaya"]
thislist.extend(tropical)
print(thislist)                              #['apple', 'banana', 'watermelon', 'cherry', 'mango', 'pineapple', 'papaya']

#The 'del' keyword removes the specified index item
del thislist[0]
print(thislist)                              #['banana', 'watermelon', 'cherry', 'mango', 'pineapple', 'papaya']

print("*********************************")
#Short is case sensitive - alwasys capital letter comes first.
thislist1 = ["orange", "mango", "kiwi", "pineapple", "banana"]
thislist1.sort()
print(thislist1)                             #['banana', 'kiwi', 'mango', 'orange', 'pineapple']
#Now lower case letter comes first
thislist1.sort(key = str.lower)
print(thislist1)                             #['banana', 'cherry', 'Kiwi', 'Orange']

thislist1.sort(reverse = True)
print(thislist1)                             #['pineapple', 'orange', 'mango', 'kiwi', 'banana']

mylist = thislist1.copy()
print(mylist)                                #["orange", "mango", "kiwi", "pineapple", "banana"]

print("*********************************")
# convert tuple to list
result = list((1, 2, 3))                    # [1, 2, 3]
print(result)

# convert string to list
result = list("Hello")                      # ['H', 'e', 'l', 'l', 'o']
print(result)

# convert dictionary to list
result = list({2: 4, 10: 20})               # [2, 10]
print(result)

# convert set to list
result = list({1, 2, 3})                    # [1, 2, 3]
print(result)