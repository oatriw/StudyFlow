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