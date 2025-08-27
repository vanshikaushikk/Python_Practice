

'''def show (n):

    if(n==0):
        return
    print (n)
    show (n-1)

show(100)'''


a = int(input("Enter the number: "))
b = input("enter you choice: A or D: ")
if(b == "A"):
    while(a<=100):
        print(a)
        a +=1
else:
    while(0 <= a <= 100):
        print(a)
        a -=1





