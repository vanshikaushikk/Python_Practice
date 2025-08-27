def Fact(n):
    if(n==0 or n==1):
        return 1
    else:
        return n* Fact(n-1)
    
num = 5
print(Fact(num))    

    