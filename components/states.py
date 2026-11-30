"""Shared loading and error states."""

import flet as ft
import theme


@ft.component
def LoadingState(message: str = "Loading your planner…"):
    return ft.Container(
        expand=True,
        alignment=ft.Alignment.CENTER,
        content=ft.Column(
            tight=True,
            spacing=theme.Space.M,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[ft.ProgressRing(), ft.Text(message, color=ft.Colors.ON_SURFACE_VARIANT)],
        ),
    )


@ft.component
def ErrorState(message: str, on_retry=None):
    return ft.Container(
        expand=True,
        alignment=ft.Alignment.CENTER,
        padding=theme.Space.XL,
        content=ft.Column(
            tight=True,
            spacing=theme.Space.M,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Icon(ft.Icons.ERROR_OUTLINE, size=theme.Size.ICON_LARGE, color=ft.Colors.ERROR),
                ft.Text("Something went wrong", theme_style=theme.Text.TITLE),
                ft.Text(message, color=ft.Colors.ON_SURFACE_VARIANT, text_align=ft.TextAlign.CENTER),
                *([ft.OutlinedButton("Try again", on_click=on_retry)] if on_retry else []),
            ],
        ),
    )
