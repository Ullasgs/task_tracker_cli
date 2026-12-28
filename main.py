import json
import sys
import datetime


operation = sys.argv[1:]

action = operation[0]

if action == "add":
    if len(operation)!=2 or type(operation[1])!=str:
        print("Incorrect input format, type task-cli help to learn more")
        exit()
    else: 
        id = 0
        try:
            with open("tasks.json","r") as f:
                check = json.load(f)
                if len(check)==0:
                    id = 1
                else :
                    id = int(check[-1]["id"])+1
                    
        except FileNotFoundError:
            id = 1
            with open("tasks.json", "w") as file:
                new_data = []
                json.dump(new_data,file,indent=4)


        data = []
        with open("tasks.json","r") as f:
            data = json.load(f)

        cur_time = datetime.datetime.now().strftime("%d/%b/%Y, %H:%M:%S")

        new_task = {
                    "id": int(id),
                    "description": f"{operation[1]}",
                    "status": "to-do",
                    "createdAt" : cur_time,
                    "updatedAt" : cur_time,
                }
        data.append(new_task)

        with open("tasks.json","w", encoding="utf-8") as f:
            json.dump(data, f, indent = 4)


    