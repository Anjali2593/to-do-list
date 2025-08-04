ASK_FILE='tasks.txt'
def load_tasks():
    try:
        with open(TASK_FILE,'r') as f:
            return [line.strip() for line in f.readlines()]
    except FileNotFoundError:
        return[]
def save_tasks(tasks):
    with open(TASK_FILE,'w') as f:
        for task in tasks:
            f.write(task + '\n')
def view_tasks(tasks):
    if not tasks:
        print("your to-do list is empty.")
    else:
        print("\nYour To-Do List:")
        for idx,task in enumerate(tasks,1):
            print(f"{idx}.{task}")
    print()
def add_tasks(tasks):
    task=input("Enter a new task: ").strip()
    if task:
        tasks.append(task)
        save_tasks=(tasks)
        print(f"Task added:{task}")
    else:
        print("Empty task not added.")
def remove_task(tasks):
    view_tasks(tasks)
    try:
        index=int(input("Enter the task number to remove: "))
        if 1<=index<=len(tasks):
            removed=tasks.pop(index-1)
            save_tasks(tasks)
            print(f"Task removed:{removed}")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")
def main():
    print("===Simple To-Do List Applicaton===")
    tasks=load_tasks()
    while True:
        print("\nChoose an option:")
        print("1.view tasks") 
        print("2.Add tasks") 
        print("3.Remove tasks") 
        print("4.Exit")   
        chioce=input("Enter Your Chioce(1-4): ").strip()
        if chioce=='1':
            view_tasks(tasks)
        elif chioce=='2':
            add_tasks(tasks)
        elif chioce=='3':
            remove_task(tasks)
        elif chioce=='4':
            print("goodbye! Your tasks are stored.")
            break
        else:
            print("Invalid chioce.please select from 1 to 4.")
if __name__=='__main__':
    main()


