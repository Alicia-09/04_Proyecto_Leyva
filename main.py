import flet as ft
from login import login_view
from alumnos import alumnos_view
from consulta_alumnos import consulta_view

def main(page: ft.Page):

    page.title = "Sistema Escolar"
    page.bgcolor = ft.Colors.LIGHT_BLUE_50
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.vertical_alignment = ft.MainAxisAlignment.CENTER

    def route_change(e):
        page.views.clear()

        if page.route == "/":
            page.views.append(login_view(page))

        elif page.route == "/alumnos":
            page.views.append(alumnos_view(page))

        elif page.route == "/consulta":
            page.views.append(consulta_view(page))

        page.update()

    page.on_route_change = route_change

    page.go("/")
    route_change(None)

ft.app(target=main)