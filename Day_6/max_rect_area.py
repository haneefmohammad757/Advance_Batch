heights = list(map(int,input().split()))
maxArea = 0
n = len(heights)
st = []
for i in range(n+1):
    curr = heights[i] if i < n else 0
    while st and heights[st[-1]] > curr:
        h = heights[st.pop()]
        left = -1 if len(st) == 0 else st[-1]
        width = i - left - 1
        maxArea = max(maxArea,h * width)
    st.append(i)
print(maxArea)