import array
n=int(input())
w=array.array('i')
for i in range(n):
    data=int(input())
    w.append(data)
sum=0
for i in w:
    sum+=i
print(sum)