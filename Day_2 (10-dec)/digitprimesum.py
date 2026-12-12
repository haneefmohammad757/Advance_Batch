import math
def nprime(n):
    s=2
    c=0
    while c!=n:
        if s<4:
            s+=1
            c+=1
        else:
            for i in range(2,int(math.sqrt(s)) + 1):
                if s % i == 0:
                    s += 1
                    break
            else:
                c += 1
                s += 1
    return s-1
n = int(input("Enter n:"))
sum = 0
temp = n
while temp!=0:
    rem = temp % 10 
    sum += nprime(rem)
    temp //= 10
print(sum)                 
