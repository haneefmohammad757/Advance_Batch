n = 15
queue=[0]*n

st = -1
en = -1
def push(queue,ele):
    global st, en
    if st == n - 1:
        print("Queue is full")
    else:
        if st == -1:
            st = 0
        en+=1
        queue[en] = ele
        s = en
        while s > st:
            queue[s],queue[s-1] = queue[s-1],queue[s]
            s-=1
def pop(queue):
    global st, en
    if en == -1:
        print("Queue is empty")
    else:
        print("Popped:", queue.pop(st))
        en-=1
        if en == -1:
            st = -1
def display(queue):
    if en == -1:
        print("Queue is empty")
    else:
        for i in range(st,en+1):
            print(queue[i],end=" ")
        print()
def seek(queue):
    if en == -1:
        print("Queue is empty")
    else:
        print("Top:",queue[st])
def remove(queue,ele):
    if en == -1:
        print("Queue is empty")
    else:
        i = queue.index(ele)
        if i != -1:
            for i in range(i - 1,-1,-1):
                queue[i + 1] = queue[i]
            queue[st] = ele
            print("Removed:",queue.pop(i))
            en-=1
            if en == -1:
                st = -1
        else:
            print("Element not found in queue")
while True:
    print("1. Push")
    print("2. Pop")
    print("3. Display")
    print("4. Seek")
    print("5. Remove")
    print("6. Exit")
    choice = int(input("Enter your choice:"))
    if choice == 1:
        ele = int(input("Enter element to push:"))
        push(queue,ele)
    elif choice == 2:
        pop(queue)
    elif choice == 3:
        display(queue)
    elif choice == 4:
        seek(queue)
    elif choice == 5:
        ele = int(input("Enter element to remove:"))
        remove(queue,ele)
    elif choice == 6:
        break