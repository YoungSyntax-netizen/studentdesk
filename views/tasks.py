from datetime import date, timedelta

import flet as ft
import theme
from components.records import TaskCard
from components.screen import PrimaryAction, Screen
from components.states import ErrorState, LoadingState
from state import StateContext


@ft.component
def TasksScreen():
    state = ft.use_context(StateContext)
    opened, set_opened = ft.use_state(False)
    title, set_title = ft.use_state("")
    course, set_course = ft.use_state("")
    due, set_due = ft.use_state((date.today() + timedelta(days=1)).isoformat())
    submitted, set_submitted = ft.use_state(False)

    def open_form():
        set_title("")
        set_course("")
        set_due((date.today() + timedelta(days=1)).isoformat())
        set_submitted(False)
        set_opened(True)

    async def save_task():
        set_submitted(True)
        if not title.strip():
            return
        await state.add_task(title, course, due)
        set_opened(False)
        set_title("")
        set_course("")

    due_options = [
        (date.today(), "Today"),
        (date.today() + timedelta(days=1), "Tomorrow"),
        (date.today() + timedelta(days=3), "In 3 days"),
        (date.today() + timedelta(days=7), "Next week"),
    ]
    ft.use_dialog(
        ft.AlertDialog(
            modal=True,
            title=ft.Text("Add a task"),
            content=ft.Column(
                tight=True,
                spacing=theme.Space.M,
                horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
                controls=[
                    ft.TextField(
                        label="Task title",
                        value=title,
                        autofocus=True,
                        error="Give this task a name" if submitted and not title.strip() else None,
                        on_change=lambda e: set_title(e.control.value),
                        on_submit=save_task,
                    ),
                    ft.TextField(label="Course or subject", value=course, on_change=lambda e: set_course(e.control.value)),
                    ft.Dropdown(
                        label="Due date",
                        value=due,
                        expand=True,
                        options=[ft.DropdownOption(key=day.isoformat(), text=label) for day, label in due_options],
                        on_select=lambda e: set_due(e.control.value),
                    ),
                ],
            ),
            actions=[
                ft.TextButton("Cancel", on_click=lambda: set_opened(False)),
                ft.FilledButton("Add task", icon=ft.Icons.ADD, on_click=save_task),
            ],
            on_dismiss=lambda: set_opened(False),
        ) if opened else None
    )

    if state.status == "loading":
        body = LoadingState()
    elif state.status == "error":
        body = ErrorState("Planner data couldn't be loaded. Please try again.", on_retry=state.load)
    else:
        open_items = sorted((task for task in state.tasks if not task.done), key=lambda task: task.due)
        completed = sorted((task for task in state.tasks if task.done), key=lambda task: task.due)
        body = ft.Column(
            expand=True,
            scroll=ft.ScrollMode.AUTO,
            spacing=theme.Space.L,
            controls=[
                ft.Text(f"{len(open_items)} tasks to tackle · {len(completed)} completed", color=ft.Colors.ON_SURFACE_VARIANT),
                ft.Text("To do", theme_style=theme.Text.TITLE),
                *([TaskCard(task, key=task.id) for task in open_items] or [ft.Text("Nothing on your list — add a task when you’re ready.", color=ft.Colors.ON_SURFACE_VARIANT)]),
                *([ft.Text("Completed", theme_style=theme.Text.TITLE)] if completed else []),
                *[TaskCard(task, key=task.id) for task in completed],
            ],
        )
    return Screen("Tasks", body, tab="/tasks", primary=PrimaryAction("Add task", ft.Icons.ADD, open_form))
