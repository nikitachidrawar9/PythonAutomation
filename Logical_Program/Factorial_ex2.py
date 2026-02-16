class demo:
    def f1(self):
        fact=1 #always start with 1
        num=5
        #num=int(input("Enter factrotal"))
        for i in range(1,num+1):
            fact=fact*i
        print(fact)

d=demo()
d.f1()
