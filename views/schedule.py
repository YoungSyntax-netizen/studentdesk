from datetime import date, timedelta

import flet as ft
import theme
from components.records import card_style
from components.screen import Screen
from components.states import ErrorState, LoadingState
from state import StateContext


@ft.component
def ScheduleScreen():
    state = ft.use_context(StateContext)
    today = date.today()
    monday = today - timedelta(days=today.weekday())

    if state.status == "loading":
        body = LoadingState()
    elif state.status == "error":
        body = ErrorState("Your class schedule couldn't be loaded.", on_retry=state.load)
    else:
        week = [monday + timedelta(days=index) for index in range(5)]
        sections = []
        for day in week:
            sessions = sorted((item for item in state.classes if item.weekday == day.weekday()), key=lambda item: item.start)
            cards = [
                card_style(
                    ft.Row(
                        spacing=theme.Space.M,
                        controls=[
                            ft.Container(width=theme.Space.XS, height=theme.Size.ACCENT_BAR, border_radius=theme.Radius.S, bgcolor=ft.Colors.PRIMARY),
                            ft.Column(
                                expand=True,
                                spacing=theme.Space.XS,
                                controls=[
                                    ft.Text(session.title, theme_style=theme.Text.TITLE),
                                    ft.Text(f"{session.course}  ·  {session.room}", theme_style=theme.Text.LABEL, color=ft.Colors.ON_SURFACE_VARIANT),
                                ],
                            ),
                            ft.Column(
                                horizontal_alignment=ft.CrossAxisAlignment.END,
                                spacing=theme.Space.XS,
                                controls=[
                                    ft.Text(session.start, weight=ft.FontWeight.W_600),
                                    ft.Text(session.end, theme_style=theme.Text.LABEL, color=ft.Colors.ON_SURFACE_VARIANT),
                                ],
                            ),
                        ],
                    )
                )
                for session in sessions
            ]
            if cards:
                sections.extend([ft.Text(f"{day:%A}  ·  {day:%b} {day.day}", theme_style=theme.Text.TITLE), *cards])
        body = ft.Column(
            expand=True,
            scroll=ft.ScrollMode.AUTO,
            spacing=theme.Space.M,
            controls=[
                ft.Container(
                    padding=theme.Space.XL,
                    border_radius=theme.Radius.L,
                    bgcolor=theme.SURFACE_TINT,
                    content=ft.Row(
                        spacing=theme.Space.M,
                        controls=[
                            ft.Icon(ft.Icons.CALENDAR_MONTH, size=theme.Size.ICON_LARGE, color=ft.Colors.PRIMARY),
                            ft.Column(
                                spacing=theme.Space.XS,
                                controls=[
                                    ft.Text("Your weekly rhythm", theme_style=theme.Text.TITLE),
                                    ft.Text(f"Week of {monday:%b} {monday.day}", color=ft.Colors.ON_SURFACE_VARIANT),
                                ],
                            ),
                        ],
                    ),
                ),
                *(sections or [ft.Text("No classes are scheduled for this week.", color=ft.Colors.ON_SURFACE_VARIANT)]),
            ],
        )
    return Screen("Schedule", body, tab="/schedule")
