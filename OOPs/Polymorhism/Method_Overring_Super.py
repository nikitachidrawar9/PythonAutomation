#Super class
class A:
    def m1(self):
        print("M1")

#Sub class
class B(A):
    def m1(self): #Method override from super class to subclass

        super().m1() # Super keyword is used to call super class method
        print("m2")

subclass=B()
subclass.m1()