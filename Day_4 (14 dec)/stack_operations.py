from operator import index


def push(stack,ele,size):
    if len(stack) < size:
        stack.append(ele)
        print(stack[::-1])
    else:
        print("Stack is full")
def pop(stack):
    if len(stack) == 0:
        print("Stack is empty")
    else:
        stack.pop()
        print(stack[::-1])
def seek(stack):
    if len(stack) == 0:
        print("Stack is empty")
    else:
        print(stack[-1])
def top(stack):
    if len(stack) == 0:
        print("Stack is empty")
    else:
        print(len(stack) - 1)
def remove(stack,ele):
    if len(stack) == 0:
        print("Stack is empty")
    else:
        i = index(stack, ele)
        if i != -1:
            stack.pop(i)
            print(stack)
        else:
            print("Element not found in stack")
def display(stack):
    if len(stack) == 0:
        print("Stack is empty")
    else:
        print(stack[::-1])
stack = []
while True:
    print("1. Push")
    print("2. Pop")
    print("3. Seek")
    print("4. Top")
    print("5. Remove")
    print("6. Display")
    print("7. Exit")
    choice = int(input("Enter your choice:"))
    if choice == 1:
        ele = int(input("Enter element to push:"))
        push(stack,ele,15)
    elif choice == 2:
        pop(stack)
    elif choice == 3:
        seek(stack)
    elif choice == 4:
        top(stack)
    elif choice == 5:
        ele = int(input("Enter element to remove:"))
        remove(stack,ele)
    elif choice == 6:
        display(stack)
    elif choice == 7:
        break
