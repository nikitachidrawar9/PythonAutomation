#Global variable declaration
num =10
def f1(): #function declaration
    print(num*num) #function body
f1() #called function

class A:
    def f1(self):
        print("addition of " , num+num)

a=A() #object created
a.f1() # called method
