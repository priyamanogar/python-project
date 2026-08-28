# basic syntax
d={"a":1 ,"b":2}
d1={}
print(d)
print(d1)

#addind and updateing new value
d2={}
d2["Yes"]=1
d2["No"]=2
print(d2)

 #accessing a value in dicti
d3={"red":4,"black":8}
print(d3["red"])
print(d3["black"])

#get method()
d4={"apple":3,"cherry":6,"black berry":15}
print(d4.get("black berry"))
print(d4.get("mango"))

#checking key exit
d5={"grapes":1,"kiwi":4,"jack fruit":6}
print("grapes" in d5)

#(i)looping in dicti
for value in d5.values( ):
    print(value)

 #(ii)print  keys in dicti
for key in d5:
 print(key)  

 #(iii) print keys and values in dicti
 for key,value in d5.items( ):
    print(key,value)

#count letter in words
word="love you"
count={ }
for ch in word:
      count [ch]=count.get(ch,0)+1
print(count)

#all dicit
d6={"a":1,"b":3,"c":6,"d":5}
print(sum(d6.values()))
print(d6.values())
print(d6.keys())

#sort dicti
d7={"c":-1,"a":5,"b":0}
print(dict(sorted(d7.items())))

#mergee dict
d8={"a":28}
d9={"b":9}
d8.update(d9)
print(d8)

#create dict from two list
keys=["a","b","c"]
values=[1,3,7]
print(dict(zip(keys,values)))

#check twodict are equal
d8={"a":1,"b":2}
d9={"b":2,"a":1}
print(d8==d9)

# mimimum value in dict
d10={"b":2,"a":1,"c":-4}
print(min(d9,key=d9.get))

#total numb er of keys in digit
d11={"q":3,"r":5,"s":8}
print(len(d11))

#common keys bet two dict
d12={"a":10,"b":5}
d13={"t":10,"b":53}
print(set(d12.keys())&set(d13.keys()))
print(set(d12.values())&set(d13.values()))

#convert dict to list of tuples
d14={"a":6,"b":8}
print(list(d14.items()))

#copy dict
d15=d14.copy()
d15["c"]=9
print(d15,d14)

#PRINT UNIQUE values
d16={"a":4,"b":6,"c":4,"e":3}
print(set(d16.values()))