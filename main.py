import sys
from operations import *

operation = sys.argv[1:]
action = operation[0]

#adding into the file
if action == "add":
    if len(operation)!=2 or type(operation[1])!=str:
        print("Incorrect inputs given, Enter task-cli help for more info")
        exit()
    add_task(operation[1])

if action == "update":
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
    