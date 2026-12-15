s = input()
s = s[::-1]
st = []

for i in s:
    if i.isalnum():
        st.append(i)
    else:
        x = st.pop()
        y = st.pop()
        st.append(f"({x}{i}{y})")

print(st.pop())
