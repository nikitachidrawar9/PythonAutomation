class demo:

    @staticmethod  #static method declare  using @staticmethod
    def method1(): #declartion method using def and methodname():
        print("static method")

        #non static method
    def method2(self, num1,num2):
        print("addition of numbers" , num1+num2)
    @staticmethod
    def method3(num1,num2):
        print("multiplication of numbers", num1*num2)


#Created object of class
d=demo()
demo.method1() # calling static method using classname.methodname()

demo.method3(3,6) # calling static method using classname.methodname()

d.method2(10,2) #calling non static method using object of class