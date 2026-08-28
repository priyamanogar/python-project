l1=[1,4,6,8,9]
print(set(l1))


s1={1,2,3,}
s1.update([5,6,7])
print(s1)

s2={1,3,5,6,7}
s2.discard(5)
print(s2)

s3={1,2,3,4,5}
s4={6,7,8,9}
print(s3.isdisjoint(s4))

s5={1,2,3}
s6={1,2,3,4,5}
print(s5.issubset(s6))
print(s6.issuperset(s5))