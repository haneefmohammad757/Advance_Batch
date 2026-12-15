s = input()
st = []
for i in s:
    if i.isalnum():
        st.append(i)
    else:
        x = st.pop()
        y = st.pop()
        st.append(i + y + x)
print(st.pop())