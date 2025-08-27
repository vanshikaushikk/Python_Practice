def cal(a,b):
    operation = input("Enter the Operation to be performed: +, -, /, *, % : ")
    if(operation == "+"):
        print(a+b)
    elif(operation == "-"):
        print(a-b)
    elif(operation == "/"):
        if(b == 0):
            print("Invalid")
        else:
            print(a/b)
    elif(operation == "*"):
        print(a*b)
    elif(operation == "%"):
        print(a%b)
    

a = float(input("Enter the First Number: "))    
b = float(input("Enter the Second Number: "))
print(cal(a,b))
