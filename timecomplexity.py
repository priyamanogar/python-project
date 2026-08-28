#0(1)
a=12
b=24
print(a+b)

#accessing value o(1)
a=[12,4,55,6]
print(a[3])

#o(n)
n=5
for i in range(n):
    print(i,end=" ")

    #o(n log n)
for i in range (n):
     for j in range(n):
          print("*",end=" ")
     print( ) 