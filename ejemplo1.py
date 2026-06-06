
import flet as ft
import mysql.connector
import hashlib

# funcion encriptar con hash
# *******************************************

def encriptar(password):

    return hashlib.sha256(
        password.encode()
    ).hexdigest()

    # *** configuracion ventana ****
def main(page: ft.Page):

    page.title = "Login Sistema Escolar"

    page.bgcolor = ft.Colors.LIGHT_BLUE_50

    page.horizontal_alignment = (
        ft.CrossAxisAlignment.CENTER
    )

    page.vertical_alignment = (
        ft.MainAxisAlignment.CENTER
    )

    # conexion mysql
    # *******************************************

    try:

        conexion = mysql.connector.connect(

            host="localhost",
            user="root",
            password="",
            port=3307

        )

        cursor = conexion.cursor()

        cursor.execute(
            "CREATE DATABASE IF NOT EXISTS escuela"
        )

        cursor.execute(
            "USE escuela"
        )

        cursor.execute("""

            CREATE TABLE IF NOT EXISTS usuarios(

                id INT AUTO_INCREMENT PRIMARY KEY,

                usuario VARCHAR(50) UNIQUE,

                password VARCHAR(255)

            )

        """)

        conexion.commit()

        print("✅ Base de datos lista")

    except Exception as e:

        print("❌ Error de conexión")
        print(e)

        return

    # Campos de texto login
    # *******************************************
    usuario = ft.TextField(
        label="Usuario",
        width=250
    )

    password = ft.TextField(
        label="Contraseña",
        password=True,
        can_reveal_password=True,
        width=250
    )

    # Campos de texto registro
    # *******************************************

    usuario_nuevo = ft.TextField(
        label="Nuevo Usuario",
        width=250
    )

    password_nueva = ft.TextField(
        label="Contraseña",
        password=True,
        can_reveal_password=True,
        width=250
    )

    confirmar = ft.TextField(
        label="Confirmar Contraseña",
        password=True,
        can_reveal_password=True,
        width=250
    )

    resultado = ft.Text()

    # formulario registro
    # *******************************************

    formulario_registro = ft.Column(

        [

            ft.Divider(),

            ft.Text(
                "CREAR CUENTA",
                size=18,
                weight="bold"
            ),

            usuario_nuevo,
            password_nueva,
            confirmar

        ],

        visible=False,

        horizontal_alignment=(
            ft.CrossAxisAlignment.CENTER
        )

    )

    # Mostrar registro y boton 
    # *******************************************
    def mostrar_registro(e):

        formulario_registro.visible = (
            not formulario_registro.visible
        )

        btn_registrar.visible = (
            formulario_registro.visible
        )

    page.update()

    # funcion registrar 
    # *******************************************

    def registrar(e):

        try:

            if not usuario_nuevo.value \
            or not password_nueva.value \
            or not confirmar.value:

                resultado.value = (
                    "⚠️ Complete todos los campos"
                )

                resultado.color = "red"

                page.update()

                return

            if password_nueva.value != confirmar.value:

                resultado.value = (
                    "⚠️ Las contraseñas no coinciden"
                )

                resultado.color = "red"

                page.update()

                return

            cursor.execute(

                """

                SELECT *

                FROM usuarios

                WHERE usuario=%s

                """,

                (usuario_nuevo.value,)

            )

            existe = cursor.fetchone()

            if existe:

                resultado.value = (
                    "⚠️ El usuario ya existe"
                )

                resultado.color = "orange"

                page.update()

                return

            sql = """

                INSERT INTO usuarios
                (usuario,password)

                VALUES(%s,%s)

            """

            valores = (

                usuario_nuevo.value,

                encriptar(
                    password_nueva.value
                )

            )

            cursor.execute(
                sql,
                valores
            )

            conexion.commit()

            resultado.value = (
                "✅ Cuenta creada correctamente"
            )

            resultado.color = "green"

            usuario_nuevo.value = ""
            password_nueva.value = ""
            confirmar.value = ""

        except Exception as e:

            resultado.value = (
                f"❌ Error: {e}"
            )

            resultado.color = "red"

        page.update()

    # funcion login 
    # *******************************************

    def iniciar_sesion(e):

        try:

            if not usuario.value \
            or not password.value:

                resultado.value = (
                    "⚠️ Complete usuario y contraseña"
                )

                resultado.color = "red"

                page.update()

                return

            sql = """

                SELECT *

                FROM usuarios

                WHERE usuario=%s
                AND password=%s

            """

            valores = (

                usuario.value,

                encriptar(
                    password.value
                )

            )

            cursor.execute(
                sql,
                valores
            )

            acceso = cursor.fetchone()

            if acceso:

                resultado.value = (
                    "✅ Bienvenido al sistema"
                )

                resultado.color = "green"

                # AQUÍ DESPUÉS
                # ABRIRÁS EL CRUD

            else:

                resultado.value = (
                    "❌ Usuario o contraseña incorrectos"
                )

                resultado.color = "red"

        except Exception as e:

            resultado.value = (
                f"❌ Error: {e}"
            )

            resultado.color = "red"

        page.update()

    # BOTONES
    # *******************************************

    btn_ingresar = ft.ElevatedButton(
        "Ingresar",
        on_click=iniciar_sesion,
        width=250
    )

    btn_crear = ft.TextButton(
        "¿No tienes cuenta? Crear cuenta",
        on_click=mostrar_registro
    )

    btn_registrar = ft.ElevatedButton(
    "Registrar",
    on_click=registrar,
    width=250,
    visible=False
    )

    # INTERFAZ
    # *******************************************

    page.add(

        ft.Container(

            content=ft.Column(

                [

                    ft.Text(

                        "INICIO DE SESIÓN",

                        size=24,

                        weight="bold"
                    ),

                    usuario,

                    password,

                    btn_ingresar,

                    btn_crear,

                    formulario_registro,

                    btn_registrar,

                    resultado

                ],

                horizontal_alignment=(
                    ft.CrossAxisAlignment.CENTER
                ),

                spacing=10

            ),

            width=420,

            padding=20,

            bgcolor=ft.Colors.WHITE,

            border_radius=15

        )

    )

ft.app(target=main)