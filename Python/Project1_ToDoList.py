task_lists = []

while True:
    print("\n")
    print("1. Add task \n2. Remove task \n3. View task \n4. Exit")
    choice = input("enter your choice")

    if choice == "1":
        task = input("enter task: ")
        task_lists.append(task)

    elif choice == "2":
        task = input("enter task to remove")
        task_lists.remove(task)

    elif choice == "3":
        print("your all tasks:",task_lists)
    
    elif choice == "4":
        break

    else:
        print("invalid choice")

