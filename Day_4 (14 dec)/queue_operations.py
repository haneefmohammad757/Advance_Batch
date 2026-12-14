def enqueue(queue, ele):
    queue.append(ele)

def dequeue(queue):
    if len(queue) == 0:
        print("Queue is empty")
    else:
        queue.pop(0)
def remove(queue, ele):
    if len(queue) == 0:
        print("Queue is empty")
    else:
        i = index(queue, ele)
        if i != -1:
            queue.pop(i)
            print(queue)
        else:
            print("Element not found in queue")


queue = []
while True:
    print("1. Enqueue")
    print("2. Dequeue")
    print("3. Display")
    print("4. Exit")
    choice = int(input("Enter your choice:"))
    if choice == 1:
        ele = int(input("Enter element to enqueue:"))
        enqueue(queue,ele)
    elif choice == 2:
        dequeue(queue)
    elif choice == 3:
        print(queue)
    elif choice == 4:
        break