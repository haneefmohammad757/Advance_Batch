nums = list(map(int,input().split()))
res=[1] * len(nums)
st=[]
for i in range(len(nums)):
    while len(st) > 0  and nums[st[-1]] <= nums[i]:
        st.pop()
    if len(st)==0:
        res[i] = i + 1
    else:
        res[i] = i - st[-1]
    st.append(i)
print(res)
