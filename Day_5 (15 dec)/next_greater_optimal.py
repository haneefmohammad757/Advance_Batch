nums = list(map(int,input().split()))
"""
ans = [-1]*len(nums)
st = [0]*len(nums)

top = -1
for i in range(len(nums)-1,-1,-1):
    s = nums[i]
    while top >= 0 and st[top] <= s:
        top -= 1
    if top != -1:
        ans[i] = st[top]
    top+=1
    st[top] = s
print(ans)

"""
st=[]
i = len(nums) - 1
ans=[-1]*len(nums)
while i >= 0:
    while len(st) != 0 and st[-1] <= nums[i]:
        st.pop()
    if len(st) > 0:
        ans[i] = st[-1]
    st.append(nums[i])
    i -= 1
print(ans)