#Data stored in keys and value
dict={"abc":65.1,"xyz":65.1, "pqr":89,"acb":10} #duplicate value not allow for key
#Ex = "abc" -key == #duplicate value not allow for key
#65.1 - value ==  #duplicate data allow for values
#order maintain
print(dict)
print(len(dict)) # get length

print("get value of specific key") #to print the specific value of the key
print(dict["abc"])

print("add new key and value")
dict["ann"]=78.1
print(dict)

print("update /modify  value of specific key")
dict["ann"]=90
print(dict)

print("remove/ delete specific key and value")
dict.pop("pqr")
print(dict)
dict.popitem() # last inserted data removed from dictonary using popitem()
print(dict)

print("check key exist in dict")
print("abc" in dict)  # call key then - in function then dict object

print("------get the all keys-------")
allkeys=dict.keys()
print(allkeys) #option1
for i in allkeys: # option2 using for loop
    print(i)


print("-------get the all values--------")
allvalues=dict.values()
print(allvalues)  #option1
for i in allvalues: # option2 using for loop
    print(i)

print("------get the all keys and value------ ")
allitems=dict.items()
print(allitems) #option1
for keys, values in allitems:
    print(keys , " : " , values)




