from dataclasses import dataclass

@dataclass
class Task:
    id: int
    title: str
    deadline: str
    priority: int = 1
    completed: bool = False

tasks = []

def add_task(task: Task):
    tasks.append(task)
    return task

def get_tasks():
    return tasks

def complete_task(task_id: int):
    for task in tasks:
        if task.id == task_id:
            task.completed = True
            return task
    return None

def delete_task(task_id: int):
    for task in tasks:
        if task.id == task_id:
            tasks.remove(task)
            return True
    return False

def update_task_deadline_priority(task_id: int, deadline: str, priority: int):
    if priority < 1:
        return None

    for task in tasks:
        if task.id == task_id:
            task.deadline = deadline
            task.priority = priority
            return task
    return None
