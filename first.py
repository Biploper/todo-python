import json
import os
import platform

def clear_screen():
    if (platform.system() == 'Windows'):
        os.system('cls')
    else:
        os.system('clear')

def startApp():
    

    


    print(
        "Welcome to Python Todo-CLI\n"
        "You have the following options:\n"
        "1. Add Task\n"
        "2. View Tasks\n"
        "3. Update Task\n"
        "4. Delete Task\n"
    )

    return int(input("Enter your choice: "))

def greatestId(taskList):
        idArray = []
        for task in taskList:
            idArray.append(task["id"])
        idArray.sort()
        return idArray[-1]
    

def addTask(task):
    with open("tasks.json", "r") as file:
        taskList = json.load(file)

    
    taskList.append({
        "id": greatestId(taskList) + 1,
        "taskName": task,
        "status": "Pending"
    })

    with open("tasks.json", "w") as file:
        json.dump(taskList, file, indent=4)

    print("\n✅ Task Added Successfully!")
    input("\nPress Enter to continue...")


def toggleAddTask():
    print("\n=== Add Task ===")
    task = input("Enter your task: ")
    addTask(task)


def toggleViewTasks():
    with open("tasks.json", "r") as file:
        tasks = json.load(file)

    print("\n===== TASKS =====\n")

    for task in tasks:
        print(f'{task["id"]}. {task["taskName"]} [{task["status"]}]')
    return tasks

    


def toggleUpdateTask():
    print("You are in Update Task Mode")
    tasks = toggleViewTasks()

    
    editIndex = int(input("\nSelect the task that you want to update: ")) - 1
    print(f'Current Task: {tasks[editIndex]["taskName"]}')
    newTaskName = input("New Task Name: ")
    tasks[editIndex]["taskName"] = newTaskName 

    with open("tasks.json", "w") as file:
        json.dump(tasks, file, indent=4)

    print("\n✅ Task Added Successfully!")
    input("\nPress Enter to continue...")
    # Now I want to write the existing taskName in the terminal and let the user to edit it and then save it but how?


def toggleDeleteTask():
    print("You are in Delete Task Mode")
    tasks = toggleViewTasks()

    
    editIndex = int(input("\nSelect the task that you want to delete: ")) - 1
    print(f'Task to be deleted: {tasks[editIndex]["taskName"]}')

    
    isSure = input("Are you sure that you want to delete this task? y/n")
    match isSure:
        case 'y':
            tasks.remove(tasks[editIndex])
            print("Task Deleted Successfully")
            with open("tasks.json", "w") as file:
                json.dump(tasks, file, indent=4)


        case 'n':
            clear_screen()
            toggleDeleteTask()
        case _:
            print("Invalid Repsonse")
            input("\nPress Enter to continue...")


    

    

    
    input("\nPress Enter to continue...")


while True:
    choice = startApp()

    match choice:
        case 1:
            toggleAddTask()

        case 2:
            toggleViewTasks()
            input("\nPress Enter to continue...")

        case 3:
            toggleUpdateTask()

        case 4:
            toggleDeleteTask()

        case _:
            print("Invalid Choice")
            input("\nPress Enter to continue...")