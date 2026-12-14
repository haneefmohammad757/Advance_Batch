def enqueue(queue, ele):
    queue.append(ele)


def dequeue(queue):
    if len(queue) == 0:
        print("Queue is empty")
    else:
        print("Deleted:", queue.pop(0))


def remove(queue, ele):
    if len(queue) == 0:
        print("Queue is empty")
        return

    try:
        index = queue.index(ele)
    except ValueError:
        print("Element not found in queue")
        return

    print("Removed:", queue.pop(index))
    print(queue)
def rear(queue):
    if len(queue) == 0:
        print("Queue is empty")
    else:
        print(queue[-1])
def front(queue):
    if len(queue) == 0:
        print("Queue is empty")
    else:
        print(queue[0])

queue = []
while True:
    print("1. Enqueue")
    print("2. Dequeue")
    print("3. Display")
    print("4. Remove")
    print("5. Front")
    print("6. Rear")
    print("7. Exit")
    choice = int(input("Enter your choice:"))
    if choice == 1:
        ele = int(input("Enter element to enqueue:"))
        enqueue(queue,ele)
    elif choice == 2:
        dequeue(queue)
    elif choice == 3:
        print(queue)
    elif choice == 4:
        s = int(input("Enter Element to remove:"))
        remove(queue,s)
    elif choice == 5:
        rear(queue)
    elif choice == 6:
        front(queue)
    elif choice == 7:
        break    