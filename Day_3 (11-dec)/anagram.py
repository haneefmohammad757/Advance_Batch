s1=input("Enter s1:")
s2=input("Enter s2:")
if len(s1)!=len(s2):
    print("Not Anagram")
else:

    d={}
    for ch in s1:
        if ch in d:
            d[ch]+=1
        else:
            d[ch]=1
    for ch in s2:
        if ch in d:
            d[ch]-=1
        else:
            d[ch]=1
    for k in d:
        if d[k]!=0:
            print("Not anagram")
            break
    else:
        print("Anagram")
