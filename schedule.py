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

def get_daily_schedule(items: list[ScheduleItem], date: str):
    return [item for item in items if item.date == date]

def calculate_workload(items: list[ScheduleItem]):
    return sum(item.duration for item in items)