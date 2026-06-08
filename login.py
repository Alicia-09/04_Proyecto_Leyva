import flet as ft
from database import conectar
import hashlib

def encriptar(password):
    return hashlib.sha256(password.encode()).hexdigest()


def login_view(page: ft.Page):
    print("LOGIN VIEW CARGADO")
    try:
        conexion = conectar()
        cursor = conexion.cursor()
    except Exception as e:
        print("❌ Error de conexión", e)
        return ft.View(route="/", controls=[ft.Text("Error de conexión")])

    # Campos de texto login
    # *******************************************
    usuario = ft.TextField(
        label="Usuario", 
        width=250,
        border_color="#C4B5FD",
        focused_border_color="#7C3AED",
        cursor_color="#7C3AED")
    
    password = ft.TextField(
        label="Contraseña", 
        password=True, 
        can_reveal_password=True, 
        width=250,
        border_color="#C4B5FD",
        focused_border_color="#7C3AED",
        cursor_color="#7C3AED")

    # Campos de texto registro
    # *******************************************
    usuario_nuevo = ft.TextField(
        label="Nuevo Usuario",
        width=250,
        border_color="#C4B5FD",
        focused_border_color="#7C3AED",
        cursor_color="#7C3AED"
    )

    password_nueva = ft.TextField(
        label="Contraseña",
        password=True,
        can_reveal_password=True,
        width=250,
        border_color="#C4B5FD",
        focused_border_color="#7C3AED",
        cursor_color="#7C3AED"
    )

    confirmar = ft.TextField(
        label="Confirmar Contraseña",
        password=True,
        can_reveal_password=True,
        width=250,
        border_color="#C4B5FD",
        focused_border_color="#7C3AED",
        cursor_color="#7C3AED"
    )

    resultado = ft.Text()

    # formulario registro
    # *******************************************

    formulario_registro = ft.Column(
        [
            ft.Divider(
                color="#DDD6FE",
                thickness=1),
            ft.Text("CREAR CUENTA", size=18, weight="bold"),
            usuario_nuevo,
            password_nueva,
            confirmar
        ],
        visible=False,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER
    )

    # Mostrar registro y boton 
    # *******************************************
    def mostrar_registro(e):
        formulario_registro.visible = not formulario_registro.visible
        btn_registrar.visible = formulario_registro.visible
        page.update()

    # funcion registrar 
    # *******************************************
    def registrar(e):
        try:
            if not usuario_nuevo.value\
            or not password_nueva.value\
            or not confirmar.value:
                
                resultado.value = "⚠️ Complete todos los campos"
                resultado.color = "red"
                page.update()
                return

            if password_nueva.value != confirmar.value:
                resultado.value = "⚠️ Las contraseñas no coinciden"
                resultado.color = "red"
                page.update()
                return

            cursor.execute("SELECT * FROM usuarios WHERE usuario=%s", (usuario_nuevo.value,))
            if cursor.fetchone():
                resultado.value = "⚠️ El usuario ya existe"
                resultado.color = "orange"
                page.update()
                return

            cursor.execute(
                "INSERT INTO usuarios (usuario,password) VALUES (%s,%s)",
                (usuario_nuevo.value, encriptar(password_nueva.value))
            )

            conexion.commit()

            resultado.value = "✅ Cuenta creada correctamente"
            resultado.color = "green"

            usuario_nuevo.value = ""
            password_nueva.value = ""
            confirmar.value = ""

        except Exception as e:
            resultado.value = f"❌ Error: {e}"
            resultado.color = "red"

        page.update()

        
    # funcion login 
    # *******************************************

    def iniciar_sesion(e):
        try:
            if not usuario.value or not password.value:
                resultado.value = "⚠️ Complete usuario y contraseña"
                resultado.color = "red"
                page.update()
                return

            cursor.execute(
                "SELECT * FROM usuarios WHERE usuario=%s AND password=%s",
                (usuario.value, encriptar(password.value))
            )

            acceso = cursor.fetchone()

            if acceso:
                resultado.value = "✅ Bienvenido al sistema"
                resultado.color = "green"
                page.update()

                page.go("/alumnos")

            else:
                resultado.value = "❌ Usuario o contraseña incorrectos"
                resultado.color = "red"

        except Exception as e:
            resultado.value = f"❌ Error: {e}"
            resultado.color = "red"

        page.update()

    # BOTONES
    # *******************************************
    btn_ingresar = ft.ElevatedButton(
        "Ingresar",
        on_click=iniciar_sesion,
        width=250,
        bgcolor="#7C3AED",
        color="white")
    
    btn_crear = ft.TextButton(
        "¿No tienes cuenta? Crear cuenta",
        on_click=mostrar_registro,
        style=ft.ButtonStyle(
        color="#7C3AED"
        )
    )

    btn_registrar = ft.ElevatedButton(
        "Registrar",
        on_click=registrar,
        width=250,
        visible=False,
        bgcolor="#10B981",
        color="white"
    )

    return ft.View(
        route="/",
        bgcolor="#EDE9FE",
        vertical_alignment=ft.MainAxisAlignment.CENTER,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        controls=[
            ft.Container(
                width=420,
                padding=20,
                bgcolor="#FFFFFF",
                border_radius=15,
                shadow=ft.BoxShadow(
                    blur_radius=20,
                    spread_radius=2,
                    color="#00000030"
                ),
                content=ft.Column(
                    [
                        ft.Text(
                            "INICIO DE SESIÓN",
                            size=24,
                            weight="bold",
                            color="#5B21B6"
                        ),
                        usuario,
                        password,
                        btn_ingresar,
                        btn_crear,
                        formulario_registro,
                        btn_registrar,
                        resultado
                    ],
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=10,
                    tight=True
                )
            )
        ]
    )