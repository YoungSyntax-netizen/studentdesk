"""Versioned on-device storage for planner data."""

import json
import logging
from dataclasses import asdict

import flet as ft

from data import seed_planner
from models import ClassSession, Note, Task

log = logging.getLogger(f"app.{__name__}")
PREFIX = "student_desk."
KEY_VERSION = PREFIX + "version"
KEY_DATA = PREFIX + "planner"
SCHEMA_VERSION = 1


class Storage:
    def __init__(self):
        self.prefs = ft.SharedPreferences()

    async def load_planner(self) -> tuple[list[Task], list[ClassSession], list[Note]]:
        version = await self.prefs.get(KEY_VERSION)
        raw = await self.prefs.get(KEY_DATA)
        if version is None or not raw:
            data = seed_planner()
            await self.prefs.set(KEY_VERSION, SCHEMA_VERSION)
            await self.prefs.set(KEY_DATA, json.dumps(data))
        else:
            if version < SCHEMA_VERSION:
                log.info("migrating planner store from v%s to v%s", version, SCHEMA_VERSION)
                await self.prefs.set(KEY_VERSION, SCHEMA_VERSION)
            data = json.loads(raw)
        return (
            [Task(**item) for item in data.get("tasks", [])],
            [ClassSession(**item) for item in data.get("classes", [])],
            [Note(**item) for item in data.get("notes", [])],
        )

    async def save_planner(self, tasks: list[Task], classes: list[ClassSession], notes: list[Note]) -> None:
        data = {
            "tasks": [asdict(item) for item in tasks],
            "classes": [asdict(item) for item in classes],
            "notes": [asdict(item) for item in notes],
        }
        await self.prefs.set(KEY_DATA, json.dumps(data))
