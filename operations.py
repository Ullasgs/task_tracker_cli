import json
import datetime

def add_task(task): 
    id = 0
    #check if file exists then assign id
    try:
        with open("tasks.json","r") as f:
            check = json.load(f)
            if len(check)==0:
                id = 1
            else :
                id = int(check[-1]["id"])+1
    #create file if not exists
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
                "description": f"{task}",
                "status": "to-do",
                "createdAt" : cur_time,
                "updatedAt" : cur_time,
            }
    data.append(new_task)
    with open("tasks.json","w", encoding="utf-8") as f:
        json.dump(data, f, indent = 4)
    return


def update_task(id, desc):
    data = []
    with open("tasks.json","r") as f:
        data = json.load(f)
    
        found=0
        for i in data:
            if i["id"] == id :
                found = 1
                i["description"] = desc
                i["updatedAt"] = datetime.datetime.now().strftime("%d/%b/%Y, %H:%M:%S")
                with open("tasks.json","w") as f:
                    json.dump(data,f,indent=4)
                print(f"Task {id} updated.")
                break
        if found == 0:
            print(f"No task with id {id}")
    return