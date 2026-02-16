class A:
    num=10 #Class variable declared
    num1=20 #Class variable declared
    def f1(self):
        print("Addition of", self.num+self.num1)

a=A()
a.f1()
