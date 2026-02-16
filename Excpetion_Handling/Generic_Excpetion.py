print("To handle generic exception program ")
#to handle any type of generic exception in program
num1=10
num2=0
print("program started")
try:
    print(num1/num2)

except Exception as e:
    print("Generic exception  handled ",e)

print("program ended")