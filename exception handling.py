
try:
    a=10
    b=0
    print(a/b)
except ZeroDivisionError:
    print("Error:can't divisible by zero")
finally:
    print("exception completed")

# divisible by two values
try:
      a=int(input())
      b=int(input())
      print(a/b)
except ValueError:
     print("Error:invalid input")
except ZeroDivisionError:
    print("Error:can't divisible by zero")
else:
    print("no error",a/b)
finally:
    print("exception completed")
    
# index error
try:
    a=[1,3,4,5]
    print(a[6])
except IndexError:
     print("can't find this index")
except ZeroDivisionError:
        print("Error:can't divisible by zero")
else:
        print("no error",a/[2])
finally:
        print("exception completed")
    

    
    
    
