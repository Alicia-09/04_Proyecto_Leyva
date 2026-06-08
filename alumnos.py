import flet as ft
from database import conectar


def alumnos_view(page: ft.Page):

    try:
        conexion = conectar()
        cursor = conexion.cursor()
    except Exception as e:
        print("❌ Error de conexión:", e)
        return ft.View(
            route="/alumnos",
            controls=[ft.Text("Error de conexión a la base de datos")]
        )


    # ---------------- CAMPOS ----------------

    matricula = ft.TextField(
        label="Matrícula", 
        width=250,
        border_color="#C4B5FD",
        focused_border_color="#7C3AED",
        cursor_color="#7C3AED")
    
    apellido_paterno = ft.TextField(
        label="Apellido Paterno", 
        width=250,
        border_color="#C4B5FD",
        focused_border_color="#7C3AED",
        cursor_color="#7C3AED")
    
    apellido_materno = ft.TextField(
        label="Apellido Materno", 
        width=250,
        border_color="#C4B5FD",
        focused_border_color="#7C3AED",
        cursor_color="#7C3AED")
    
    nombres = ft.TextField(
        label="Nombre(s)", 
        width=250,
        border_color="#C4B5FD",
        focused_border_color="#7C3AED",
        cursor_color="#7C3AED")
    
    curp = ft.TextField(
        label="CURP", 
        width=250,
        border_color="#C4B5FD",
        focused_border_color="#7C3AED",
        cursor_color="#7C3AED")

    especialidad = ft.Dropdown(
        label="Especialidad",
        width=250,
        border_color="#C4B5FD",
        options=[
            ft.dropdown.Option("Programación"),
            ft.dropdown.Option("Secretariado Bilingue"),
            ft.dropdown.Option("Electrónica"),
            ft.dropdown.Option("Recursos Humanos"),
        ],
    )

    telefono = ft.TextField(
        label="Teléfono",
        width=250,
        border_color="#C4B5FD",
        focused_border_color="#7C3AED",
        cursor_color="#7C3AED")
    
    ciudad = ft.TextField(
        label="Ciudad de Origen", 
        width=250,
        border_color="#C4B5FD",
        focused_border_color="#7C3AED",
        cursor_color="#7C3AED")

    estado = ft.Dropdown(
        label="Estado",
        width=250,
        border_color="#C4B5FD",
        options=[
            ft.dropdown.Option("Chihuahua"),
            ft.dropdown.Option("Sonora"),
            ft.dropdown.Option("Coahuila"),
            ft.dropdown.Option("Durango"),
            ft.dropdown.Option("Nuevo León"),
        ],
    )

    disciplina = ft.Dropdown(
        label="Disciplina Deportiva",
        width=250,
        border_color="#C4B5FD",
        options=[
            ft.dropdown.Option("Fútbol"),
            ft.dropdown.Option("Basquetbol"),
            ft.dropdown.Option("Voleibol"),
            ft.dropdown.Option("Atletismo"),
            ft.dropdown.Option("Natación"),
            ft.dropdown.Option("Ninguno")
        ],
    )

    foto = ft.TextField(
        label="Ruta de Foto", 
        width=250,
        border_color="#C4B5FD",
        focused_border_color="#7C3AED",
        cursor_color="#7C3AED")

    resultado = ft.Text()

    def validar():
        
        if not apellido_paterno.value.replace(" ", "").isalpha():

            resultado.value = "Apellido paterno solo letras"
            resultado.color = "red"

            return False
        
        if not apellido_materno.value.replace(" ", "").isalpha():

            resultado.value = "Apellido materno solo letras"
            resultado.color = "red"

            return False
    
        if not nombres.value.replace(" ", "").isalpha():

            resultado.value = "Nombre solo letras"
            resultado.color = "red"

            return False
    
        if not ciudad.value.replace(" ", "").isalpha():

            resultado.value = "Ciudad solo letras"
            resultado.color = "red"

            return False
        
        if not matricula.value.isdigit():

            resultado.value = "Matrícula solo números"
            resultado.color = "red"

            return False

        if not matricula.value:

            resultado.value = "Matrícula obligatoria"
            resultado.color = "red"

            page.update()

            return False

        curp.value = curp.value.upper()

        if not curp.value.isalnum():

            resultado.value = "CURP inválida"
            resultado.color = "red"

            return False

        if len(curp.value) != 18:

            resultado.value = "CURP inválida"
            resultado.color = "red"

            page.update()

            return False

        if not telefono.value.isdigit():

           resultado.value = "Teléfono inválido"
           resultado.color = "red"

           page.update()

           return False

        if len(telefono.value) != 10:

            resultado.value = "Teléfono debe tener 10 dígitos"
            resultado.color = "red"

            page.update()

            return False

        return True
    

    def guardar(e):

        try:

            if not validar():
               page.update()
               return

            sql = """
                INSERT INTO alumnos(
                    matricula,
                    apellido_paterno,
                    apellido_materno,
                    nombres,
                    curp,
                    especialidad,
                    telefono,
                    ciudad_origen,
                    estado,
                    disciplina,
                    foto
                )
                VALUES(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
            """

            valores = (
                matricula.value,
                apellido_paterno.value,
                apellido_materno.value,
                nombres.value,
                curp.value.upper(),
                especialidad.value,
                telefono.value,
                ciudad.value,
                estado.value,
                disciplina.value,
                foto.value
            )

            cursor.execute(sql, valores)
            conexion.commit()

            resultado.value = "✅ Alumno registrado"
            resultado.color = "green"

        except Exception as e:
            resultado.value = f"❌ Error: {e}"
            resultado.color = "red"

        page.update()

    def limpiar(e):

            matricula.value = ""
            apellido_paterno.value = ""
            apellido_materno.value = ""
            nombres.value = ""
            curp.value = ""
            especialidad.value = None
            telefono.value = ""
            ciudad.value = ""
            estado.value = None
            disciplina.value = None
            foto.value = ""

            resultado.value = ""

            page.update()


    btn_guardar = ft.ElevatedButton(
        "Guardar",
        on_click=guardar,
        bgcolor="#10B981",
        color="white"
    )

    btn_limpiar = ft.ElevatedButton(
         "Limpiar",
         on_click=limpiar,
         bgcolor="#F59E0B",
         color="white"
    )

    btn_registros = ft.ElevatedButton(
        "Ver Registros",
        on_click=lambda e: page.go("/consulta"),
        bgcolor="#7C3AED",
        color="white"
    )

    fila1 = ft.Row(
       [matricula,especialidad],
       alignment=ft.MainAxisAlignment.CENTER
    )

    fila2 = ft.Row(
        [apellido_paterno,telefono],
        alignment=ft.MainAxisAlignment.CENTER
    )

    fila3 = ft.Row(
        [apellido_materno,ciudad],
        alignment=ft.MainAxisAlignment.CENTER
    )

    fila4 = ft.Row(
       [nombres,estado],
       alignment=ft.MainAxisAlignment.CENTER
    )

    fila5 = ft.Row(
        [curp,disciplina],
        alignment=ft.MainAxisAlignment.CENTER
    )

    fila_botones = ft.Row(
        [btn_guardar, btn_limpiar, btn_registros],
        alignment=ft.MainAxisAlignment.CENTER
    )



    
    return ft.View(
        route="/alumnos",
        bgcolor="#EDE9FE",
        vertical_alignment=ft.MainAxisAlignment.CENTER,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        controls=[
            ft.Container(
                content=ft.Column(
                    [
                        ft.Text("REGISTRO DE ALUMNOS", 
                                size=22, 
                                weight="bold",
                                color="#5B21B6"),
                        fila1,
                        fila2,
                        fila3,
                        fila4,
                        fila5,
                        foto,

                        ft.Divider(
                            color="#DDD6FE",
                            thickness=1
                        ),

                        fila_botones,
                        resultado,
                    ],
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=12,
                ),
                width=700,
                padding=20,
                bgcolor="#FFFFFF",
                border_radius=15,
                shadow=ft.BoxShadow(
                    blur_radius=20,
                    spread_radius=2,
                    color="#00000030"
                ),
            )
        ],
    )
