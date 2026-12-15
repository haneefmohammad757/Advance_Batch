s = {'-':1,'+' : 1,'*' : 2,'/' : 2,'^' : 3}
s1=input()
st=[]
postfix=""
for i in s1:
    if i.isalpha() or i.isdigit():
        postfix+=i
    elif i == '(':
        st.append(i)
    elif i == ')':
        while len(st) > 0 and st[-1] != '(':
            postfix+=st.pop()
        st.pop()
    else:
        while len(st) > 0 and st[-1] != '(' and s[i] <= s[st[-1]]:
            postfix+=st.pop()
        st.append(i)
while st:
    postfix+=st.pop()
print(postfix)