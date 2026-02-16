#user accept input
class demo:
    #User input -string
    def m1(self):
        wife=input()
        print("My name is " , wife)
        husband=input()
        print("My husband name is " , husband)
# user input - int
    def m2(self):
        num1=int(input())
        print("number of sqaure", num1*num1)

    # user input float
    def m3(self):
        num1=float(input())
        print("price for this prodcut is ", num1)
d=demo()
d.m1()
d.m2()
d.m3()

