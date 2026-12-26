from dataclasses import dataclass

@dataclass
class ScheduleItem:
    task_id: int
    title: str
    date: str
    duration: int
    priority: int = 1
    
def generate_schedule(items: list[ScheduleItem]):
    return sorted(items, key=lambda item: (item.date, -item.priority))