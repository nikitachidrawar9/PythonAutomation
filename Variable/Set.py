#create set object
st={1, 3, 5.5, "ABC", 3 ,101,99,99} #Duplicate value not allowed , Order not follow
print(st)
#size of set
print(len(st))

# add single value in set
st.add(7)
print(st)

#add multiple value in set
st.update([9,10,11])
print(st)

#remove data in set- it throw error if element doesnt exist
print("remove data in set")
st.remove(5.5)
print(st)
# discard  - no erro even if element doesnt exist

st.discard(99)
print(st)

#pop -- random element gets removed
st.pop()
print(st)

#copy data from one set to second set
print("-----copying set-------")
st2=[8,9,0,11,88]
st1=st2.copy()
print(st1)
#sort
st1=sorted(st1)
print(st1)
print(sorted(st1))

#for loop
print("******")
for i in st1:
    print(i)

# clear - clear set
st3={9,0,8,7,6,5}
st3.clear()
print(st3)
print(len(st3))

#delete
del st3

#convert the set into list
st4={1,2,4 , 3,5,7,8,6}
ls=list(st4)
print(ls)
