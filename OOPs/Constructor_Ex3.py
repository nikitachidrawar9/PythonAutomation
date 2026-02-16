#cosntructor using static method
class demo:
    def __init__(self, num):
        print("Constructor")
        self.num1=num

    @staticmethod
    def m1():
        print("Static method")
        print("Addition of ", self.num1+self.num1)

    def m2(self):
        print("Multiplication of ", self.num1*self.num1)


d=demo(4)
d.m2()
demo.m1()
