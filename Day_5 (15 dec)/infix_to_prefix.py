s = input()
s = s[::-1]
d = {'-':1,'+' : 1,'*' : 2,'/' : 2,'^' : 3}
st = []
prefix = ""
for i in s:
    if i.isalnum():
        prefix+=i
    elif i ==')':
        st.append(i)
    elif i == '(':
        while len(st) > 0 and st[-1] != ')':
            prefix+=st.pop()
        st.pop()
    else:
        while len(st) > 0 and st[-1] != ')' and ( (i == '^' and d[i] <= d[st[-1]]) or (i != '^' and d[i] < d[st[-1]])) :
            prefix += st.pop()
        st.append(i)
while len(st) > 0:
    prefix += st.pop()
prefix = prefix[::-1]
print(prefix)