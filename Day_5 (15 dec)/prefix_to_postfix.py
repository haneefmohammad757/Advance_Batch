s = input()
st = []
for i in s[::-1]:
    if i.isalnum():
        st.append(i)
    else:
        x = st.pop()
        y = st.pop()
        st.append(x+y+i)
print(st.pop())








"""
s1:reverse polish notation
s2: postfix to prefix
postfix to prefix:
if operands -> push to stack
if operator then pop 2 elements from stack and push op + 2 elements back to stack
"""