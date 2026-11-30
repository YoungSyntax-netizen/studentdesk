"""App state, responsive sizing, and top-level planner routes."""

import flet as ft
import theme
from components.screen import CompactContext
from state import AppState, StateContext
from storage import Storage
from views.home import HomeScreen
from views.notes import NotesScreen
from views.schedule import ScheduleScreen
from views.tasks import TasksScreen

ROUTES = [
    ft.Route(component=HomeScreen),
    ft.Route(path="tasks", component=TasksScreen),
    ft.Route(path="schedule", component=ScheduleScreen),
    ft.Route(path="notes", component=NotesScreen),
]


def is_compact(width) -> bool:
    return not width or width < theme.COMPACT_BREAKPOINT


@ft.component
def App():
    page = ft.context.page
    state, _ = ft.use_state(lambda: AppState(Storage()))
    compact, set_compact = ft.use_state(lambda: is_compact(page.width))

    def watch_width():
        def on_resize(e):
            set_compact(is_compact(e.width))

        page.on_resize = on_resize
        return lambda: setattr(page, "on_resize", None)

    ft.use_effect(state.load, [])
    ft.use_effect(watch_width, [])
    return StateContext(
        state,
        lambda: CompactContext(compact, lambda: ft.Router(ROUTES, manage_views=True)),
    )
