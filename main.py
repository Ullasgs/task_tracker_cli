import sys
from operations import *

try:
    operation = sys.argv[1:]
    action = operation[0]
except IndexError:
    print("Incorrect inputs given, Enter task-cli help for more info")
    exit()

#adding into the file
if action == "add":
    if len(operation)!=2 or type(operation[1])!=str:
        print("Incorrect inputs given, Enter task-cli help for more info")
        exit()
    add_task(operation[1])

elif action == "update":
    # check if id is valid
    if len(operation)!=3 or type(operation[2])!=str:
            print("Incorrect inputs given, Enter task-cli help for more info") 
            exit()
    try:
        id = int(operation[1])
    except ValueError:
        print("Incorrect inputs given, Enter task-cli help for more info") 
        exit()
    # check if inputs are correct 
    
    update_task(int(operation[1]), operation[2])

elif action == "delete":
        if len(operation)!=2:
                    print("Incorrect inputs given, Enter task-cli help for more info") 
                    exit()
        try:
            id = int(operation[1])
        except ValueError:
            print("Incorrect inputs given, Enter task-cli help for more info") 
            exit()
        # check if inputs are correct 
        
        delete_task(int(operation[1]))

elif action == "list":
    status = ["done", "todo", "in-progress"]
    if len(operation) > 2:
        print("Incorrect inputs given, Enter task-cli help for more info")
        exit()
    if len(operation)==1: list_tasks("")

    elif len(operation)==2 :
        if operation[1] in status: list_tasks(operation[1])
        else :
            print("Please choose a status out of: done, todo, in-progress")

elif action == "mark-in-progress":
    # check if inputs are correct 
    if len(operation)!=2:
        print("Incorrect inputs given, Enter task-cli help for more info") 
        exit()
    # check if id is valid
    try:
        id = int(operation[1])
    except ValueError:
        print("Incorrect inputs given, Enter task-cli help for more info") 
        exit()
    
    in_progress(int(operation[1]))

elif action == "mark-done":
    # check if inputs are correct 
    if len(operation)!=2:
        print("Incorrect inputs given, Enter task-cli help for more info") 
        exit()
    # check if id is valid
    try:
        id = int(operation[1])
    except ValueError:
        print("Incorrect inputs given, Enter task-cli help for more info") 
        exit()
    
    done(int(operation[1]))

elif action == "help":
    print("The supported commands are:")
    print("add: task-cli add \"Name of the task\"")
    print("update: task-cli update <id> \"<description to be updated>\"")
    print("mark-in-progress: task-cli mark-in-progress <id>")
    print("mark-done: task-cli mark-done <id>")
    print("delete: task-cli delete <id>")
    print("list: task-cli list <optional filter>")
    print("the optional filters (\"done\",\"todo\",\"in-progress\")")

elif action == "mark-todo":
    # check if inputs are correct 
    if len(operation)!=2:
        print("Incorrect inputs given, Enter task-cli help for more info") 
        exit()
    # check if id is valid
    try:
        id = int(operation[1])
    except ValueError:
        print("Incorrect inputs given, Enter task-cli help for more info") 
        exit()
    
    todo(int(operation[1]))


else:
    print("Incorrect inputs given, Enter task-cli help for more info")
    exit()