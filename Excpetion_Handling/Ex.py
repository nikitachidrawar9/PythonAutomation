print("Correct way of use of generic exception ")
print("Program started")
num1=10
num2=0
try:
    print(num1/num2)
except ValueError:
    print("Value error")
except ZeroDivisionError:
    print("Division by zero")
except Exception:
    print("Generic exception")
print("Program ended")

print("Alternative way of use of generic exception ")
print("Program started")
num1=10
num2=0
try:
    print(num1/num2)
except:
    print(" exception")

#---------print("finally block program")----------
finally:
    print("finally block program")
print("program ended")


