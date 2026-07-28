thisset = {"apple", "banana", "cherry"}
for x in thisset:
  print(x)                       #apple
                                 #banana
                                 #cherry

"""
Join Sets:
There are several ways to join two or more sets in Python.
The 'union()' and 'update()' methods joins all items from both sets.
The 'intersection()' method keeps ONLY the duplicates.
The 'difference()' method keeps the items from the first set that are not in the other set(s).
The 'symmetric_difference()' method keeps all items EXCEPT the duplicates.
"""
set1 = {"a", "b", "c"}
set2 = {1, 2, 3}
set3 = set1.union(set2)
print(set3)                #{1, 2, 3, 'c', 'b', 'a'}

set3 = set1 | set2
print(set3)                #{1, 2, 3, 'c', 'b', 'a'}

lset1 = {"a", "b", "c"}
lset2 = {1, 2, 3}
lset3 = {"John", "Elena"}
lset4 = {"apple", "bananas", "cherry"}

myset = lset1.union(lset2, lset3, lset4)
print(myset)                              #{1, 2, 3, 'John', 'a', 'apple', 'b', 'cherry', 'Elena', 'bananas', 'c'}

myset1 = lset1 | lset2 | lset3 |lset4
print(myset1)                             #{1, 2, 3, 'John', 'a', 'apple', 'b', 'cherry', 'Elena', 'bananas', 'c'}

st1 = {"apple", "banana", "cherry"}
st2 = {"google", "microsoft", "apple"}
st3 = st1.intersection(st2)
print(st3)                                #{'apple'}

st3 = st1 & st2
print(st3)                                #{'apple'}

st1.intersection_update(st2)
print(st1)                                #{'apple'}

setl1 = {"apple", 1,  "banana", 0,2, "cherry"}
setl2 = {False, "google", 1, "apple", 2, True}
setl3 = setl1.intersection(setl2)
print(setl3)                                    #{False, 1, 2, 'apple'}

setl3 = setl1.difference(setl2)
print(setl3)                                    #{'banana', 'cherry'}

setl3 = setl1 - setl2
print(setl3)                                    #{'cherry', 'banana'}

setl1.difference_update(setl2)
print(setl1)                                    ##{'cherry', 'banana'}

setl3 = setl1.symmetric_difference(setl2)
print(setl3)                                    #{False, 1, 2, 'apple', 'banana', 'google', 'cherry'}

setl3 = setl1 ^ setl2
print(setl3)                                    #{False, 1, 2, 'apple', 'banana', 'google', 'cherry'}

setl1.symmetric_difference_update(setl2)
print(setl1)                                    #{False, 1, 2, 'apple', 'banana', 'google', 'cherry'}

x = frozenset({"apple", "banana", "cherry"})
print(x)                                        #frozenset({'banana', 'cherry', 'apple'})
print(type(x))                                  #<class 'frozenset'>