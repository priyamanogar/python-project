t=(1,3,3,4)
print(t)
l=list(t)
l.append(5)
print(tuple(l))

#countoccur.py
t1=(1,2,2,4,5)
print(t1.count(6))

#concatrnateoccur.py
t2=(1,2,3)
t3=(4,5,6)
print(t2+t3)

#slicing a tuple
t4=(1,2)
print(t4*3)
t5=(1,2,3,4,5)
print(t5[1:4])  

#index x
t6=(1,2,2,4,5)
print(t6.count(4))
print(t6.index(5))                                                                                               

#max and min and tuple.py
t7=(1,3,2,0)
print(max(t7),min(t7))

#sorted tuple
t8=(4,5,61,0)
print(tuple(sorted(t8)))

#check membership()
t9="apple,banana,cherry"
print("cherry" in t9)

#some of two elementg()
t10=(1,3,3,3)
print(sum(t10))

#swap two tuple
t11=(1,2)
t12=(3,4)
t11,t12=t12,t11
print(t11,t12)

#lenght of tuple
t13=(1,2,3,4,5)
print(len(t13))

#reverse of tuple
t14=(1,3,5,6,7,8)
print(t14[::-1])