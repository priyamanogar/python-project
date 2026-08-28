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

#key error
try:
       dict={"berry":1,"cherry":2}
       print(dict["kivi"])   
except KeyError:
       print("Error: the key is does't exist")
finally:
       print("it is a finally block")
       
#name error
try:
        print(a)
except NameError:
       print("Error: the variable is does't exist")
finally:
       print("it is a finally block")

#unbound local error
def check_score():
       try:
              print(score)
              score=90
       except UnboundLocalError:
              print("Error:you must assign the value first")
check_score()