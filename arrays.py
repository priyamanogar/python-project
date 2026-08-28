#INTEGER ARRAYS
import array 
P=array.array ('i',[23,56,876,98])
for i in P:
    print(i,end=" ")

#FLOATING ARRAYS
import array 
P=array.array ('f',[23,5.6,8.76,9.8])
for i in P:
    print(i,end=" ")

# use input program
import array 
n=int(input())
a=array.array('i')
for i in  range(n):
    M=int(input())
    a.append(M)
for i in a:
    print(i,end=" ")