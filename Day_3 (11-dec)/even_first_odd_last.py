s=list(map(int,input().split()))

i = 0
j = len(s) - 1

while i < j :
    if s[i] % 2 == 0:
        i+=1
    elif s[j] % 2 != 0:
        j-=1
    else:
        s[i],s[j]=s[j],s[i]
        i+=1
        j-=1
print(s)
