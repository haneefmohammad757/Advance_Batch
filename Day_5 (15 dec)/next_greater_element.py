nums = list(map(int,input("Enter elements: ").split()))
res = []
for i in range(len(nums)):
    for j in range(i+1,len(nums)):
        if nums[j]> nums[i]:
            res.append(nums[j])
            break
    else:
        res.append(-1)
print(res)