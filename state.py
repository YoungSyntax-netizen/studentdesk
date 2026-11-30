"""Shared planner state and actions."""

import logging
import uuid
from dataclasses import replace
from datetime import date

import flet as ft

from models import ClassSession, Note, Task
from storage import Storage

log = logging.getLogger(f"app.{__name__}")
StateContext = ft.create_context(None)


@ft.observable
class AppState:
    def __init__(self, storage: Storage):
        self._storage = storage
        self.status = "loading"
        self.tasks: list[Task] = []
        self.classes: list[ClassSession] = []
        self.notes: list[Note] = []

    async def load(self) -> None:
        self.status = "loading"
        try:
            self.tasks, self.classes, self.notes = await self._storage.load_planner()
            self.status = "ready"
        except Exception:
            log.exception("Couldn't load planner data")
            self.status = "error"

    async def _save(self) -> None:
        try:
            await self._storage.save_planner(self.tasks, self.classes, self.notes)
        except Exception:
            log.exception("Couldn't save planner data")

    async def add_task(self, title: str, course: str, due: str) -> None:
        task = Task(uuid.uuid4().hex[:10], title.strip(), course.strip() or "Personal", due)
        self.tasks = [task, *self.tasks]
        await self._save()

    async def toggle_task(self, task_id: str) -> None:
        self.tasks = [replace(task, done=not task.done) if task.id == task_id else task for task in self.tasks]
        await self._save()

    async def add_note(self, title: str, course: str, body: str) -> None:
        note = Note(uuid.uuid4().hex[:10], title.strip(), course.strip() or "General", body.strip(), date.today().isoformat())
        self.notes = [note, *self.notes]
        await self._save()

    async def delete_note(self, note_id: str) -> None:
        self.notes = [note for note in self.notes if note.id != note_id]
        await self._save()
