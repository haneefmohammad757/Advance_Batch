import math
def isprime(n):
    if n<2:
        return False
    for i in range(2,int(math.sqrt(n))+1):
        if n%i==0:
            return False
    return True
n = int(input("Enter n:"))
temp = n
temp1=n
f = 0
while temp1!=0:
    if(isprime(temp)):
        print(f"{temp} is a prime")
        f=0
    else :
        print(f"{temp} is not a prime")
        print("It is not a circular prime")
        f = 1
        break    
    temp = temp//10
    x = temp1 % 10
    temp1 = temp1 // 10
    temp = x*(10**(len(str(n))-1)) + temp    

if f == 0:
    print("It is a circular prime")
   
        

                   