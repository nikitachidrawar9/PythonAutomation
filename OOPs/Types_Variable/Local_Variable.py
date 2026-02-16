#local variable , scope within function
def f1():
     num1=10 # local variable 1 declaration
     num2=30 # local variable 2 declaration
     print("Addition of ", num1+num2)

f1()

def f2(num1,num2):# delcared function with parameter
    print("addition of ", num1+num2)
f2(10,40)

class local_variable:
    def m1(self):
     num=10  # local variable 1 declaration
     num1=20  # local variable 2 declaration
     print("mul of ", num*num1)

l=local_variable()
l.m1()

#Constructor
class B:
    def __init__(self,a):
        b=5
        self.num=a #Converted local variable into class variable using self.variablname
        self.num1=b #Converted local variable into class variable using self.variablname
        print("Addition of" ,a+b)
    def f2(self):

        print("Mul of", self.num*self.num1)
        print()


a=B(5)
a.f2()



