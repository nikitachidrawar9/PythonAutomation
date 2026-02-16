num =4
fact=1
for i in range (1, num+1): #1<5, 2<5 , 3<5,4<5,( 5<5 - condition fail)
    fact=fact*i  #1*1 =1
                 #1*2=2
                 #2*3=6
                 #6*4=24
    print(fact)


print("factorial from 1 to 10")
fact= 1
for i in range (1,10+1):
    fact=fact*i
    print(fact)
