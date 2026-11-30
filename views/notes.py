import flet as ft
import theme
from components.records import NoteCard
from components.screen import PrimaryAction, Screen
from components.states import ErrorState, LoadingState
from state import StateContext


@ft.component
def NotesScreen():
    state = ft.use_context(StateContext)
    opened, set_opened = ft.use_state(False)
    title, set_title = ft.use_state("")
    course, set_course = ft.use_state("")
    body_text, set_body_text = ft.use_state("")
    submitted, set_submitted = ft.use_state(False)

    def open_form():
        set_title("")
        set_course("")
        set_body_text("")
        set_submitted(False)
        set_opened(True)

    async def save_note():
        set_submitted(True)
        if not title.strip() or not body_text.strip():
            return
        await state.add_note(title, course, body_text)
        set_opened(False)
        set_title("")
        set_course("")
        set_body_text("")

    ft.use_dialog(
        ft.AlertDialog(
            modal=True,
            title=ft.Text("New study note"),
            content=ft.Column(
                tight=True,
                spacing=theme.Space.M,
                horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
                controls=[
                    ft.TextField(
                        label="Note title",
                        value=title,
                        autofocus=True,
                        error="Add a title" if submitted and not title.strip() else None,
                        on_change=lambda e: set_title(e.control.value),
                        on_submit=save_note,
                    ),
                    ft.TextField(label="Course or subject", value=course, on_change=lambda e: set_course(e.control.value)),
                    ft.TextField(
                        label="Your notes",
                        value=body_text,
                        multiline=True,
                        min_lines=3,
                        max_lines=6,
                        error="Write a few details to save this note" if submitted and not body_text.strip() else None,
                        on_change=lambda e: set_body_text(e.control.value),
                    ),
                ],
            ),
            actions=[
                ft.TextButton("Cancel", on_click=lambda: set_opened(False)),
                ft.FilledButton("Save note", icon=ft.Icons.SAVE_OUTLINED, on_click=save_note),
            ],
            on_dismiss=lambda: set_opened(False),
        ) if opened else None
    )

    if state.status == "loading":
        body = LoadingState()
    elif state.status == "error":
        body = ErrorState("Your notes couldn't be loaded.", on_retry=state.load)
    else:
        body = ft.Column(
            expand=True,
            scroll=ft.ScrollMode.AUTO,
            spacing=theme.Space.M,
            controls=[
                ft.Text("Keep the useful bits close by.", color=ft.Colors.ON_SURFACE_VARIANT),
                *([NoteCard(note, key=note.id) for note in state.notes] or [
                    ft.Container(
                        padding=theme.Space.XL,
                        border=ft.Border.all(1, ft.Colors.OUTLINE),
                        border_radius=theme.Radius.M,
                        content=ft.Column(
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            spacing=theme.Space.S,
                            controls=[
                                ft.Icon(ft.Icons.MENU_BOOK, size=theme.Size.ICON_LARGE, color=ft.Colors.PRIMARY),
                                ft.Text("Your study notes live here", theme_style=theme.Text.TITLE),
                                ft.Text("Save a useful idea, reminder, or class summary.", text_align=ft.TextAlign.CENTER, color=ft.Colors.ON_SURFACE_VARIANT),
                            ],
                        ),
                    )
                ]),
            ],
        )
    return Screen("Notes", body, tab="/notes", primary=PrimaryAction("New note", ft.Icons.ADD, open_form))
