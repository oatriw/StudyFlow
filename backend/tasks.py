from dataclasses import dataclass

@dataclass
class Task:
    id: int
    title: str
    deadline: str
    priority: int = 1
    completed: bool = False