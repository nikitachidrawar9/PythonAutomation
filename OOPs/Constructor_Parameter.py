# user define constructor with parameter

class demo:
    # constructor declare
    def __init__(self,num): #local variable of constructor
        self.num1=num # assign local variable value into class variable , num=local variable
        # and access within  constructor body , self.num1= class variable
        print("running constructor")

    def squareofNum(self):
        print(self.num1*self.num1)

    def cubeOfNum(self):
        print(self.num1**3)

d=demo(6)
d.squareofNum()
d.cubeOfNum()

