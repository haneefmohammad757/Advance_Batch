def isprime(s):
    if s<2:
        return False
    else:
        for i in range(2,int(s**(0.5)) + 1):
            if s % i == 0:
                return False
    return True

s=list(map(int,input().split()))

i = 0
j = len(s) - 1

while i < j :
    if isprime(s[i]):
        i+=1
    elif not isprime(s[j]):
        j-=1
    else:
        s[i],s[j]=s[j],s[i]
        i+=1
        j-=1
print(s)