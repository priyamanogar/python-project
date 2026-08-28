#sum of n natural number
def sum(n):
    if n==0:
            return 0  
    return n+sum(n-1)
n=4
print(sum(n))