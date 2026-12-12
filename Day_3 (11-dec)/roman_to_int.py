n = input()
ans = 0
num = 0
for i in range(len(n)-1,-1,-1):
    match (n[i]) :
        case 'I' :
            num = 1
        case 'V':
            num=5
        case 'X':
            num=10
        case 'L':
            num=50
        case 'C':
            num=100
        case 'D':
            num=500
        case 'M':
            num=1000
    if 4* num < ans :
        ans -= num
    else :
        ans += num
print(ans)
"""
Another way to convert roman to integer is by using dictionary.
s=input()
d={'M':1000, 'D' : 500, 'c' : 100, 'L' : 50 , 'X' : 10, 'V' : 5, 'I' : 1}
ans = 0
for i in range(len(s)-1):
    if d[s[i]] >= d[s[i+1]]:
        ans += d[s[i]]
    else:
        ans-= d[s[i]]

print(ans)

"""