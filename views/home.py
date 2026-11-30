from datetime import date

import flet as ft
import theme
from components.records import TaskCard, card_style
from components.screen import PrimaryAction, Screen
from components.states import ErrorState, LoadingState
from state import StateContext


@ft.component
def HomeScreen():
    state = ft.use_context(StateContext)
    page = ft.context.page
    today = date.today()
    open_tasks = [task for task in state.tasks if not task.done]
    upcoming = sorted(open_tasks, key=lambda task: task.due)[:3]

    def open_tasks_page():
        page.navigate("/tasks")

    if state.status == "loading":
        body = LoadingState()
    elif state.status == "error":
        body = ErrorState("Planner data couldn't be loaded. Please try again.", on_retry=state.load)
    else:
        body = ft.Column(
            expand=True,
            scroll=ft.ScrollMode.AUTO,
            spacing=theme.Space.XL,
            controls=[
                ft.Container(
                    padding=theme.Space.XL,
                    border_radius=theme.Radius.L,
                    bgcolor=ft.Colors.PRIMARY,
                    content=ft.Column(
                        spacing=theme.Space.S,
                        controls=[
                            ft.Text(f"{today:%A}, {today:%B} {today.day}", theme_style=theme.Text.LABEL, color=ft.Colors.ON_PRIMARY),
                            ft.Text("A little more focus,\na lot less juggling.", theme_style=theme.Text.HERO, weight=ft.FontWeight.W_700, color=ft.Colors.ON_PRIMARY),
                            ft.Text("Your classes, tasks, and notes — all in one place.", theme_style=theme.Text.BODY, color=ft.Colors.ON_PRIMARY),
                        ],
                    ),
                ),
                ft.Row(
                    spacing=theme.Space.M,
                    controls=[
                        _StatCard("To do", str(len(open_tasks)), ft.Icons.ASSIGNMENT_OUTLINED),
                        _StatCard("Done", str(sum(task.done for task in state.tasks)), ft.Icons.CHECK_CIRCLE_OUTLINE),
                        _StatCard("Notes", str(len(state.notes)), ft.Icons.EVENT_NOTE),
                    ],
                ),
                ft.Column(
                    spacing=theme.Space.M,
                    controls=[
                        ft.Row(
                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                            controls=[ft.Text("Coming up", theme_style=theme.Text.TITLE), ft.TextButton("All tasks", on_click=open_tasks_page)],
                        ),
                        *([TaskCard(task, key=task.id) for task in upcoming] or [
                            card_style(ft.Text("You're all caught up. Enjoy the breathing room!", color=ft.Colors.ON_SURFACE_VARIANT))
                        ]),
                    ],
                ),
                _StudyPrompt(),
            ],
        )
    return Screen(
        "Student Desk",
        body,
        tab="/",
        primary=PrimaryAction("Open tasks", ft.Icons.ASSIGNMENT_OUTLINED, open_tasks_page),
    )


@ft.component
def _StatCard(label: str, value: str, icon: ft.IconData):
    return ft.Container(
        expand=True,
        padding=theme.Space.M,
        border=ft.Border.all(1, ft.Colors.OUTLINE),
        border_radius=theme.Radius.M,
        bgcolor=ft.Colors.SURFACE,
        content=ft.Column(
            spacing=theme.Space.S,
            controls=[
                ft.Icon(icon, color=ft.Colors.PRIMARY),
                ft.Text(value, theme_style=theme.Text.DISPLAY, weight=ft.FontWeight.W_700),
                ft.Text(label, theme_style=theme.Text.LABEL, color=ft.Colors.ON_SURFACE_VARIANT),
            ],
        ),
    )


@ft.component
def _StudyPrompt():
    return card_style(
        ft.Row(
            spacing=theme.Space.M,
            controls=[
                ft.Icon(ft.Icons.LIGHTBULB, color=ft.Colors.PRIMARY, size=theme.Size.ICON_MEDIUM),
                ft.Column(
                    expand=True,
                    spacing=theme.Space.XS,
                    controls=[
                        ft.Text("Study tip", theme_style=theme.Text.TITLE),
                        ft.Text("Try a 25-minute focus block, then take a short reset break.", color=ft.Colors.ON_SURFACE_VARIANT),
                    ],
                ),
            ],
        )
    )
