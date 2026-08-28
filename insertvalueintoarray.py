import array
ar=array.array('i',[1,4,6,77,9])
ar.insert(2,5)
print(ar)


#deletion array 
import array
ar=array.array('i',[1,4,6,77,9])
ar.insert(2,5)
print(ar) 
ar.remove(77)
print(ar)

#remove by index of array
ar.pop(1)
print(ar)

#remove by last of array
ar.pop()
print(ar)

#count accerent of the elements
i=array.array('i',[10,20,20,40,20])
count=i.count(20)
count=i.count(10)
print(count)

#average of array elements

c=array.array('i',[1,2,3,4,])
avg=sum(c)/len(c)
print(avg)

#find the maximum in array with out inbulit()
import array 
n=int(input ())
a=array.array('i')
for i in range(n):
    data=int(input())
    a.append(data)
max= a[0]
for n in a :
    if n>max:
        max=n
print("maximum:",max)

# find the minimum in array without inbuilt ( )
import array 
n=int(input ())
a=array.array('i')
for i in range(n):
    data=int(input())
    a.append(data)
min= a[0]
for n in a :
    if n<min:
        min=n
print("minimum:",min)

#find sum of all element in array