arr = input()
dict={}
st = []
for i in range(len(arr)):
    if arr[i] =='[':
        st.append(i)

    if arr[i] ==']':
        if len(st) > 0:
            dict[st.pop()] = i
s = int(input("enter index: "))
while True:
    if s in dict:
        print(dict[s])
        break
    s-=1

