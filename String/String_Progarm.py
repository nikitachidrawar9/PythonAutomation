s1="nikita"
s2="Pranav"
s3="nikita"
s4=" hello my india my is is  "
s5=" Abcd "
s6= "1234"
s7="abc123"
s8=" "
print(len(s1))
print(len(s2))
print("--------")
print(s1.lower())
print(s2.lower())
print(s1.upper())
print(s1.lower())

#Compareing different string using == symbol or __eq__()method
print(s1==s2) #Compare data and case
print(s1==s3) #Compare data and case
print(s1.__eq__(s2)) #Compare data and case
print("---------")
print(s1.lower()==s3.lower()) #Compare data


# to check sub string using in keyword and contains method
print("---------")
print("ki" in s1)
#contains method
print(s1.__contains__("ki")) #original string(s1).__contains__("substring")
#to check start and end string using startswith("substring name")and endswith("Substring name")
print(s1.startswith("Ni"))

# to get single charactor or multiple charactor in string using index number
print("---------")
print(s1[1]) # to single charactor
print(s1[1:4])  #to multiple charactor [startindex:endindex]

#to get index value of string charactor
print("---------")
print(s1.find("i"))
print(s1.index("k"))


#concatation of string (Combing different string )
print("---------")
print(s1+s2)

#to remove spaces
print("----------")
print(s4.strip()) #remove spaces from both side
print(s5.lstrip()) #remove spaces from left side
print(s5.rstrip()) #remove spaces from right side

# to replace old with new
print(s4.replace("abcd","chidrawar"))
print(s4)

#to Capital to first letter
print(s1.capitalize())

#to convert first char of each word to uppercase
print(s4.title())
print("-------------")
# to check alpha
print(s1.isalpha())
# to check digit /num
print(s6.isdigit())
# to check combination alpha and num
print("------------")
print(s7.isalnum())

#to check space
print("-----------")
print(s8.isspace())

#to check count
print("------------")
print(s4.count("is"))

