#All types of variable with same name

a,b= 10,20 #Global variable

class types_variable:
    a,b=20,30 #class variable
    def add(self):
       a,b=50,20 # local variable
       print("Add of ", a+b) #Addition of local variable
       print(self.a+self.b)  #Addition of class  variable
       print(globals()["a"]+globals()["b"])   #Addition of global  variable

t=types_variable()
t.add()



