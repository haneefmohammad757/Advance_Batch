n=input()
i = 0
j = len(n) - 1
f = 0
while i <= j:
    if n[i] == n[j] :
        i+=1
        j-=1
    else:
        print("Not a palindrome")
        f = 1
        break
if f == 0:
    print("Palindrome")