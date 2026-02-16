class a:
    def m1(self,a=0,b=0,c=0,d=0):
        print(a+b)

A=a()
A.m1() # method call without parameter
A.m1(4,5) #method call with 2 parameter
A.m1(9,7,10) #method call with 3 parameter