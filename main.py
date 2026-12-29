import sys
from operations import *

operation = sys.argv[1:]
action = operation[0]

if len(operation)<1: 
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
    try:
        id = int(operation[1])
    except ValueError:
        print("Incorrect inputs given, Enter task-cli help for more info") 
        exit()
    # check if inputs are correct 
    if len(operation)!=3 or type(operation[2])!=str:
        print("Incorrect inputs given, Enter task-cli help for more info") 
        exit()
    update_task(int(operation[1]), operation[2])

elif action == "delete":
        try:
            id = int(operation[1])
        except ValueError:
            print("Incorrect inputs given, Enter task-cli help for more info") 
            exit()
        # check if inputs are correct 
        if len(operation)!=2:
            print("Incorrect inputs given, Enter task-cli help for more info") 
            exit()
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
    # check if id is valid
    try:
        id = int(operation[1])
    except ValueError:
        print("Incorrect inputs given, Enter task-cli help for more info") 
        exit()
    # check if inputs are correct 
    if len(operation)!=2:
        print("Incorrect inputs given, Enter task-cli help for more info") 
        exit()
    in_progress(int(operation[1]))

elif action == "mark-done":
    # check if id is valid
    try:
        id = int(operation[1])
    except ValueError:
        print("Incorrect inputs given, Enter task-cli help for more info") 
        exit()
    # check if inputs are correct 
    if len(operation)!=2:
        print("Incorrect inputs given, Enter task-cli help for more info") 
        exit()
    done(int(operation[1]))

else:
    print("Incorrect inputs given, Enter task-cli help for more info")
    exit()