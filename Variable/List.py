from dataclasses import replace

ls=["1","2","3"] #list object ,list declare using []
print(ls) #printed ls



ls={"1","2","3"}
print(type(ls))
print(len(ls)) #len-return the size or length of list

ls=["1","2","3","3","1"] #duplicate value
print(ls)

# for adding single value use append method at end
ls.append("5")
print(ls)

#add new data at specifice position or in between / right shift operation
ls.insert(0,5)
print(ls)

#add the multiple value in list
ls.extend([18,9,0])
print(ls)
#remove the data from list
ls.remove(5)
print(ls)
#specifice  data remove at index
ls.pop(5)
print(ls)
#replace
ls[2]=98
print(ls)

#remove last element from list
ls.pop()
print(ls)

# copied data from one list to another list
print("copy from list")
ls1=ls.copy() #ls1 new object of list
print(ls1) # copied data  from ls to ls1

# print the all data using loop
print("print all data using loop")


for i in ls:
    print(i)
#
print("*********")
for i in range(0,len(ls)-4):
  print(ls[i])
  #reverse
  print("Reverse the list")
  ls.reverse()
  print(ls)
