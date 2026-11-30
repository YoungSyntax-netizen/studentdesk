from dataclasses import dataclass


@dataclass(frozen=True)
class Task:
    id: str
    title: str
    course: str
    due: str
    done: bool = False


@dataclass(frozen=True)
class ClassSession:
    id: str
    title: str
    course: str
    weekday: int
    start: str
    end: str
    room: str


@dataclass(frozen=True)
class Note:
    id: str
    title: str
    course: str
    body: str
    updated: str
