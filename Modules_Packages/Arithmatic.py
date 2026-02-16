#To Call different module
#Called Module name using import keyword

import Sample
Sample.f1(10,20) # to call function declared in Sample module
Sample.f2(10,8) # to call function declared in Sample module

#To call class methods
m= Sample.Module1()
m.m1() # calling class method using creating object of class
m.m2() # calling class method using creating object of class
print(m.num)  #calling class variable using object of class