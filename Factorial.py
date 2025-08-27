'''num = int(input("Enter the number: "))
i = 1

while(num>=1):
    i = num*i
    num -=1
print(i)    '''



def factorial(fact):
    a = 1
    while(fact >= 1):
        a = fact*a
        fact -= 1 
    return a

num = int(input("Enter the Number: "))
print(factorial(num))    

    