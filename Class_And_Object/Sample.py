class demo:
    #class declaration
    #class body
    # members of class
    # method
    #variable
    #constructor
    #non static method/ instance method --without parameter
    def m1(self): # method declaration
        #method body
        print("method delcare inside class")

    # method with parameter
    def m2(self,num):
        print(num*num)


#call / run non static method /instance method
# 1 . create object /instance of class
# objectName =classname()
d=demo() # d -> object , demo()--> class name
d.m1() # d-. object , m1() --> method name call
d.m2(2)


