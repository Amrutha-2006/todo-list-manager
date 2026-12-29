tasks = []

def add_task():
    task = input("Enter task: ")
    tasks.append(task)
    print("Task added!")

def view_tasks():
    for task in tasks:
        print("-", task)

while True:
    print("\n1. Add Task")
    print("2. View Tasks")
    print("3. Exit")

    choice = input("Choose: ")

    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    else:
        break
def complete_task():
    view_tasks()
    if tasks:
        number = int(input("Enter completed task number: "))
        if 1 <= number <= len(tasks):
            print("Task marked as completed!")
        else:
            print("Invalid task number.")