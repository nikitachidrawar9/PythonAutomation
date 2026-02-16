print("Multiple except block progarm")
num1=10
num2=3
print("Program started ")
try:
    print(num1/num2)
except ValueError:
    print("ValueError is handled by try and except block")
except ZeroDivisionError :
    print("ZeroDivisionError is handled by try and except block")
print("Program ended ")