inp= int(input("Enter the value "))  # variable declaration with pass the value

match inp:                           #match keyword with  condition
    case 1:                          # case keyword and value
        print("today is mon")        #body
    case 2:
        print("today is tue")
    case 3:
        print("today is wed")
    case 4:
        print("today is thu")
    case 5:
        print("today is fri")
    case 6:
        print("today is sat")
    case _:                             #default case
         print("invalid input")
