x = range(10)
print(list(x))                   #[0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

x1 = range(3, 10)
print(list(x1))                  #[3, 4, 5, 6, 7, 8, 9]

x2 = range(3, 10, 2)
print(list(x2))                  #[3, 5, 7, 9]

for i in range(10):
  print(i)                       # loop print -- 1 to 10       

print(list(range(5)))            #[0, 1, 2, 3, 4]
print(list(range(1, 6)))         #[1, 2, 3, 4, 5]
print(list(range(5, 20, 3)))     #[5, 8, 11, 14, 17]

r = range(10)
print(r[2])                      # 2
print(r[:3])                     # range(0, 3)

r = range(0, 10, 2)
print(list(r))                   #[0, 2, 4, 6, 8]
print(6 in r)                    #True
print(7 in r)                    #False

print(len(r))                    # 5
                 
