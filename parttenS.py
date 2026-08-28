# n=5 
# for i in range (n):
#     for j in range(n):
#          if(i==0  or  i==n//2  or  i==n-1 or ( j==0  and  i<n//2 ) or  j==n-1 and i>n//2):
#             print("*",end=" ")
#          else: 
#              print()




n = 5

for i in range(n):
    for j in range(n):
        if (i == 0 or              # Top line
            i == n // 2 or         # Middle line
            i == n - 1 or          # Bottom line
            (j == 0 and i < n // 2) or      # Left vertical (top half)
            (j == n - 1 and i > n // 2)):   # Right vertical (bottom half)
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()
