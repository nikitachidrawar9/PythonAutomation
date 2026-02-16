#Super class
class A:
    def m1(self):
        print("Method 1 of super class A")

#Super class
class B:
    def m2(self):
        print("Method 2 of super class B ")
#Sub class
class C(A,B):
    def m3(self):
        print("method 3 of super class C")

c=C()
c.m1()
c.m2()
c.m3()