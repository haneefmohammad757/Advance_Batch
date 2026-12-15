nums = list(map(int,input("Enter elements: ").split()))
ans = []
for i in range(len(nums)):
    for j in range(i+1,len(nums)):
        if nums[j] < nums[i]:
            ans.append(nums[j])
            break
    else:
        ans.append(-1)
print(ans)