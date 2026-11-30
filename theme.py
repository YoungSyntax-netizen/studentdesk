"""Student Desk design tokens and theme setup."""

import flet as ft

SEED = "#5968C8"
SURFACE_TINT = ft.Colors.with_opacity(0.10, ft.Colors.PRIMARY)


class Space:
    XS = 4
    S = 8
    M = 12
    L = 16
    XL = 24
    XXL = 32


class Radius:
    S = 10
    M = 16
    L = 22


class Size:
    HERO = 56
    ICON_LARGE = 30
    ICON_MEDIUM = 26
    ACCENT_BAR = 56


class Text:
    DISPLAY = ft.TextThemeStyle.DISPLAY_SMALL
    HERO = ft.TextThemeStyle.HEADLINE_SMALL
    TITLE = ft.TextThemeStyle.TITLE_MEDIUM
    BODY = ft.TextThemeStyle.BODY_MEDIUM
    LABEL = ft.TextThemeStyle.LABEL_MEDIUM


MAX_CONTENT_WIDTH = 840
COMPACT_BREAKPOINT = 680


def build_theme() -> ft.Theme:
    return ft.Theme(color_scheme_seed=SEED)


def build_dark_theme() -> ft.Theme:
    return ft.Theme(color_scheme_seed=SEED)
