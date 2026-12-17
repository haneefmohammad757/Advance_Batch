nums = list(map(int,input().split()))
n = len(nums)
freq={}
for i in nums:
    if i in freq:
        freq[i] += 1
    else:
        freq[i] = 1
res= [-1]*n
st = []

for i in range(n-1,-1,-1):
    while len(st) > 0 and freq[st[-1]] <= freq[nums[i]]:
        st.pop()
    if st :
        res[i] = st[-1]
    st.append(nums[i])
print(res)

