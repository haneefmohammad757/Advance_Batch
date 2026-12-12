for i in range(4,0,-1):
    for j in range(4):
        if i + j < 4:
            print("  ",end=" ")
        else:
            print("* ",end= " ")
    print()        

"""
****
 ***
  **
   *

"""