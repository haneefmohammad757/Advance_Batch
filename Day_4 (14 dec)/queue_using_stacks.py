st1 = []
st2 = []


def enqueue(x):
    st1.append(x)


def dequeue():
    if not len(st2):
        while len(st1) > 0:
            st2.append(st1.pop())
    return st2.pop() if st2 else None
def display():
    print(st2[::-1] + st1)


while True:
    print("1. Enqueue")
    print("2. Dequeue")
    print("3. Display")
    print("4. Exit")
    choice = int(input("Enter your choice:"))
    if choice == 1:
        ele = int(input("Enter element to enqueue:"))
        enqueue(ele)
    elif choice == 2:
        print("Dequeued:", dequeue())
    elif choice == 3:
        display()
    elif choice == 4:
        break

