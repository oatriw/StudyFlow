from dataclasses import dataclass

@dataclass
class ScheduleItem:
    task_id: int
    title: str
    date: str
    duration: int
    priority: int = 1