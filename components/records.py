"""Reusable task and note cards."""

from datetime import date, timedelta

import flet as ft
import theme
from models import Note, Task
from state import StateContext


def due_label(value: str) -> str:
    due = date.fromisoformat(value)
    today = date.today()
    if due == today:
        return "Due today"
    if due == today + timedelta(days=1):
        return "Due tomorrow"
    return f"Due {due:%a}, {due:%b} {due.day}"


def card_style(content: ft.Control) -> ft.Container:
    return ft.Container(
        padding=theme.Space.L,
        border=ft.Border.all(1, ft.Colors.OUTLINE),
        border_radius=theme.Radius.M,
        bgcolor=ft.Colors.SURFACE,
        content=content,
    )


@ft.component
def TaskCard(task: Task):
    state = ft.use_context(StateContext)

    async def toggle(e):
        await state.toggle_task(task.id)

    return card_style(
        ft.Row(
            spacing=theme.Space.M,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Checkbox(value=task.done, on_change=toggle),
                ft.Column(
                    expand=True,
                    spacing=theme.Space.XS,
                    controls=[
                        ft.Text(task.title, theme_style=theme.Text.TITLE, color=ft.Colors.ON_SURFACE_VARIANT if task.done else ft.Colors.ON_SURFACE),
                        ft.Text(task.course, theme_style=theme.Text.LABEL, color=ft.Colors.ON_SURFACE_VARIANT),
                    ],
                ),
                ft.Container(
                    padding=ft.Padding.symmetric(horizontal=theme.Space.S, vertical=theme.Space.XS),
                    border_radius=theme.Radius.S,
                    bgcolor=theme.SURFACE_TINT,
                    content=ft.Text(due_label(task.due), theme_style=theme.Text.LABEL, color=ft.Colors.PRIMARY),
                ),
            ],
        )
    )


@ft.component
def NoteCard(note: Note):
    state = ft.use_context(StateContext)

    async def delete():
        await state.delete_note(note.id)

    updated = date.fromisoformat(note.updated)
    return card_style(
        ft.Column(
            spacing=theme.Space.S,
            controls=[
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    vertical_alignment=ft.CrossAxisAlignment.START,
                    controls=[
                        ft.Column(
                            expand=True,
                            spacing=theme.Space.XS,
                            controls=[
                                ft.Text(note.title, theme_style=theme.Text.TITLE),
                                ft.Text(note.course, theme_style=theme.Text.LABEL, color=ft.Colors.PRIMARY),
                            ],
                        ),
                        ft.IconButton(icon=ft.Icons.DELETE_OUTLINE, tooltip="Delete note", on_click=delete),
                    ],
                ),
                ft.Text(note.body, theme_style=theme.Text.BODY, color=ft.Colors.ON_SURFACE_VARIANT),
                ft.Text(f"Updated {updated:%b} {updated.day}", theme_style=theme.Text.LABEL, color=ft.Colors.ON_SURFACE_VARIANT),
            ],
        )
    )
