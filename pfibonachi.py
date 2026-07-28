# Replace ___ with your code
n = int(input("Enter a Number: "))
t1 = 1
t2 = 1
result = 0

# loop from 1 to n
for i in range(1,n+1):
    # print t1
    print(i, "each iteration ",t1)
    # assign the sum of t1 and t2 to result
    result = t1+t2
    # assign t2 to t1
    t1= t2
    # assign result to t2
    t2 = result

    """""
    explanation of fibonacci steps: 

Loop(i)	t1 printed	t2	result = t1 + t2  new= t1	new=t2
1	      1	        1	        2	          1	      2
2	      1	        2	        3	          2	      3
3	      2	        3	        5	          3	      5
4	      3	        5	        8	          5	      8
5	      5	        8	        13	          8	     13

    """