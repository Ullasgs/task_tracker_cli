# A task tracker within the CLI

*Built as a simple hands on learning project with no AI.*

## Setup

Run the following code in a terminal:

```bash
git clone https://github.com/Ullasgs/task_tracker_cli
cd task_tracker_cli
alias task-cli="python main.py"
```

## Usage

This task tracker can add, update, delete, track the status of a task and list tasks with filter.

To view all available commands:

```bash
task-cli help
```

To add tasks:

```python
task-cli add "Name of the task"
```

To list tasks (and to get its IDs):

```bash
# to list all tasks
task-cli list 
# to list tasks by status
task-cli list done
task-cli list todo
task-cli list in-progress
```

To update tasks:

```bash
task-cli update <id> "Updated name"
```

To delete tasks:

```bash
task-cli delete <id>
```

To update status of a task:

```bash
task-cli mark-done <id>
task-cli mark-in-progress <id>
task-cli mark-todo <id>
```

https://roadmap.sh/projects/task-tracker