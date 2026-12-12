p = 5
for i in range(3):
    for j in range(i):
        print("  ",end=" ") 
    for j in range(p):
        print("* ",end=" ")
    p-=2
    print()          
