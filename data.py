from datetime import date, timedelta

from models import ClassSession, Note, Task


def seed_planner() -> dict[str, list[dict]]:
    today = date.today()
    tasks = [
        Task("t-101", "Read chapter 6 and outline key ideas", "Psychology 101", (today + timedelta(days=1)).isoformat()),
        Task("t-102", "Finish problem set 04", "Calculus II", (today + timedelta(days=2)).isoformat()),
        Task("t-103", "Write up lab results", "Biology Lab", (today + timedelta(days=4)).isoformat()),
        Task("t-104", "Review lecture notes", "World History", today.isoformat()),
    ]
    classes = [
        ClassSession("c-1", "Calculus II", "MATH 204", 0, "09:00", "10:15", "Science 204"),
        ClassSession("c-2", "Psychology 101", "PSYC 110", 0, "11:00", "12:15", "Hall B12"),
        ClassSession("c-3", "Biology Lab", "BIOL 120", 1, "13:00", "15:00", "Lab 3"),
        ClassSession("c-4", "World History", "HIST 205", 2, "10:30", "11:45", "West 108"),
        ClassSession("c-5", "Calculus II", "MATH 204", 3, "09:00", "10:15", "Science 204"),
        ClassSession("c-6", "Writing Seminar", "WRIT 101", 4, "14:00", "15:15", "Library 2A"),
    ]
    notes = [
        Note("n-1", "Limits & continuity", "Calculus II", "A function is continuous at a point when the limit exists and matches the function's value there. Review the three conditions before the quiz.", today.isoformat()),
        Note("n-2", "Memory systems", "Psychology 101", "Working memory is limited in capacity. Connect new information to prior knowledge and use spaced retrieval to strengthen recall.", today.isoformat()),
    ]
    return {
        "tasks": [vars(item) for item in tasks],
        "classes": [vars(item) for item in classes],
        "notes": [vars(item) for item in notes],
    }
