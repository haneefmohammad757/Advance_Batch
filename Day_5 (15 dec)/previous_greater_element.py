nums = list(map(int,input().split()))
res = []
max = -1
for i in range(len(nums)):
    if max > nums[i] :
        res.append(max)
    else:
        res.append(-1)
        max = nums[i]
print(res)