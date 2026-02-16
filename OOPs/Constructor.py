#User define constructor with out parameter
class demo:
     #declare constructor
     def __init__(self):
         print("Running constructor")
     def m1(self):
         print("Running M1 method")
     def m2(self):
         print("Running m2 method")

d=demo()  #--> object creation --> constructor call--> intilize object
d.m1()
d.m2()




