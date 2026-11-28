import flet as ft

# ألوان التصميم
NAVY = "#07193E"
CARD = "#122F67"
CARD_DARK = "#0D295A"
LIME = "#C8F23A"
WHITE = "#F4F6FF"
MUTED = "#B8C1D8"
BORDER_DEFAULT = "#45608C"


def main(page: ft.Page):
    page.title = "PLC Puzzle"
    page.bgcolor = NAVY
    page.padding = 0
    page.spacing = 0
    page.theme_mode = ft.ThemeMode.DARK
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    # أبعاد شبيهة بالهاتف عند التشغيل على الحاسوب للاختبار
    page.window.width = 390
    page.window.height = 844

    # إضافة أيقونة نافذة التطبيق (ضع ملف الأيقونة في مجلد assets)
    page.window.icon = "assets/app_icon.png"

    def notify(message: str):
        page.open(
            ft.SnackBar(
                content=ft.Text(message, color=WHITE),
                bgcolor=CARD,
                duration=1500,
            )
        )

    def menu_button(label: str, icon: str, action, is_primary: bool = False):
        bg_color = LIME if is_primary else CARD_DARK
        text_color = NAVY if is_primary else WHITE
        icon_color = NAVY if is_primary else LIME
        border_color = LIME if is_primary else BORDER_DEFAULT

        btn = ft.Container(
            height=50 if is_primary else 48,
            border_radius=10,
            bgcolor=bg_color,
            border=ft.border.all(1.5 if is_primary else 1, border_color),
            ink=True,
            on_click=action,
            padding=ft.padding.symmetric(horizontal=14),
            animate=ft.Animation(150, ft.AnimationCurve.EASE_OUT),
            content=ft.Row(
                alignment=ft.MainAxisAlignment.CENTER,
                spacing=8,
                controls=[
                    ft.Icon(icon, size=20 if is_primary else 18, color=icon_color),
                    ft.Text(
                        label,
                        size=14 if is_primary else 13,
                        weight=ft.FontWeight.BOLD if is_primary else ft.FontWeight.W_600,
                        color=text_color,
                        max_lines=1,
                        overflow=ft.TextOverflow.ELLIPSIS,
                    ),
                ],
            ),
        )

        def on_hover(e):
            is_hovered = e.data == "true"
            if is_primary:
                btn.bgcolor = "#D6FA57" if is_hovered else LIME
            else:
                btn.border = ft.border.all(1, LIME if is_hovered else BORDER_DEFAULT)
                btn.bgcolor = CARD if is_hovered else CARD_DARK
            btn.update()

        btn.on_hover = on_hover
        return btn

    logo = ft.Container(
        width=72,
        height=72,
        bgcolor=WHITE,
        border_radius=12,
        alignment=ft.Alignment(0, 0),
        shadow=ft.BoxShadow(
            spread_radius=1,
            blur_radius=15,
            color="#33C8F23A",
        ),
        content=ft.Container(
            width=48,
            height=48,
            border_radius=8,
            bgcolor="#24477A",
            border=ft.Border.all(3, NAVY),
            alignment=ft.Alignment(0, 0),
            content=ft.Icon(ft.Icons.MEMORY_ROUNDED, size=32, color=LIME),
        ),
    )

    content = ft.Container(
        expand=True,
        width=430,
        padding=ft.Padding.only(left=20, right=20, top=28, bottom=20),
        content=ft.Column(
            expand=True,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=0,
            controls=[
                ft.Text("LOGIC • LEARN • WIN", size=10, color=MUTED, weight=ft.FontWeight.W_500),
                ft.Container(height=24),
                logo,
                ft.Container(height=16),
                ft.Text("PLC Puzzle", size=28, weight=ft.FontWeight.BOLD, color=WHITE),
                ft.Container(height=4),
                ft.Text(
                    "Master logic, one puzzle at a time",
                    size=12,
                    color=MUTED,
                    text_align=ft.TextAlign.CENTER,
                ),
                ft.Container(height=36),
                menu_button(
                    "Start Game",
                    ft.Icons.PLAY_CIRCLE_FILL_ROUNDED,
                    lambda _: notify("Starting a new puzzle..."),
                    is_primary=True,
                ),
                ft.Container(height=12),
                menu_button(
                    "Level Map",
                    ft.Icons.MAP_ROUNDED,
                    lambda _: notify("Choose a level"),
                ),
                ft.Container(height=12),
                ft.Row(
                    spacing=10,
                    controls=[
                        ft.Container(
                            expand=True,
                            content=menu_button(
                                "Achievements",
                                ft.Icons.EMOJI_EVENTS_ROUNDED,
                                lambda _: notify("Achievements"),
                            ),
                        ),
                        ft.Container(
                            expand=True,
                            content=menu_button(
                                "Settings",
                                ft.Icons.SETTINGS_ROUNDED,
                                lambda _: notify("Settings"),
                            ),
                        ),
                    ],
                ),
                ft.Container(expand=True),
                ft.Text("v1.0.0", size=10, color="#7182A5"),
            ],
        ),
    )

    page.add(
        ft.SafeArea(
            expand=True,
            content=ft.Container(
                expand=True,
                alignment=ft.Alignment(0, 0),
                bgcolor="#050C1E",
                content=ft.Container(
                    expand=True,
                    alignment=ft.Alignment(0, 0),
                    gradient=ft.LinearGradient(
                        begin=ft.Alignment(0, -1),
                        end=ft.Alignment(0, 1),
                        colors=["#0A214B", NAVY, "#050C1E"],
                    ),
                    content=content,
                ),
            ),
        )
    )


# تمرير مجلد assets ليتمكن التطبيق من قراءة الصور المحلية بسلاسة

if __name__ == "__main__":
    ft.run(main)
