num1=10
num2=3
try:
    print(num1/num2)

except ZeroDivisionError as e:
    print("ZeroDivisionError is handled by try and except block")
