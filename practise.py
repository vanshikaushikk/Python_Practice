'''list = []
length = int(input("Enter the length of the list: "))

i = 0
while(i <= (length-1)):
    element = int(input("Enter the element: "))
    list.append(element)
    i += 1

for el in list:
    factorial = 1
    if(el<0):
        print("does not exists")
    elif(el==0):
        print("Factorial is 1")
    else:
        for i in range (1, el+1):
            fact *= i
            print("The Factorial is: ", factorial)'''

a = 5
factorial = 1
for i in range(1, a+1):
    factorial *= i
    print("The factorial is:",factorial )



