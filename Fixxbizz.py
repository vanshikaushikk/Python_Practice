i = 1
while (i<=100):
    if(i%3==0 and i%5==0):
        print("Fizzbizz")   
    elif(i%5==0):
        print("bizz")
    elif(i%3==0):
        print("Fizz")
    else:    
        print(i)
    i+=1
