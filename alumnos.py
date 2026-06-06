import flet as ft
import mysql.connector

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
         
            CREATE TABLE IF NOT EXISTS alumnos(

                matricula VARCHAR(20) PRIMARY KEY,

                apellido_paterno VARCHAR(50),

                apellido_materno VARCHAR(50),

                nombres VARCHAR(100),

                curp VARCHAR(18),

                especialidad VARCHAR(100),

                telefono VARCHAR(10),

                ciudad_origen VARCHAR(100),

                estado VARCHAR(100),

                disciplina VARCHAR(100),

                foto VARCHAR(255)

            )
           
        """)

        conexion.commit()

        print("✅ Base de datos lista")

    except Exception as e:

        print("❌ Error de conexión")
        print(e)

        return
    
    matricula = ft.TextField(
       label="Matrícula",
       width=250
    )

    apellido_paterno = ft.TextField(
        label="Apellido Paterno",
        width=250
    )

    apellido_materno = ft.TextField(
        label="Apellido Materno",
        width=250
    )

    nombres = ft.TextField(
        label="Nombre(s)",
        width=250
    )

    curp = ft.TextField(
        label="CURP",
        width=250
    )

    especialidad = ft.Dropdown(

    label="Especialidad",

       width=250,

       options=[

           ft.dropdown.Option("Programación"),
           ft.dropdown.Option("Contabilidad"),
           ft.dropdown.Option("Electrónica"),
           ft.dropdown.Option("Administración")

       ]

    )

    telefono = ft.TextField(
        label="Teléfono",
        width=250
    )

    ciudad = ft.TextField(
        label="Ciudad de Origen",
        width=250
    )
    

    estado = ft.Dropdown(
        width=250,

        label="Estado",

        options=[

            ft.dropdown.Option("Chihuahua"),

            ft.dropdown.Option("Sonora"),

            ft.dropdown.Option("Coahuila"),

            ft.dropdown.Option("Durango"),

            ft.dropdown.Option("Nuevo León")

        ]
    )

    disciplina = ft.Dropdown(

        width=250,

        label="Disciplina Deportiva",

        options=[

            ft.dropdown.Option("Fútbol"),

            ft.dropdown.Option("Basquetbol"),

            ft.dropdown.Option("Voleibol"),

            ft.dropdown.Option("Atletismo"),

            ft.dropdown.Option("Natación")

        ]
    )

    foto = ft.TextField(

       label="Ruta de Foto",

       width=250

    )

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


    btn_guardar = ft.ElevatedButton(
        "Guardar",
        on_click=guardar
    )

    btn_limpiar = ft.ElevatedButton(
         "Limpiar"
    )

    btn_registros = ft.ElevatedButton(
        "Ver Registros"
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



    
    page.add(
    ft.Container(
        content=ft.Column(
            [
                ft.Text("REGISTRO DE ALUMNOS", size=22, weight="bold"),

                fila1,
                fila2,
                fila3,
                fila4,
                fila5,

                foto,

                fila_botones,

                resultado
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER
        ),
        width=700,
        padding=20,
        bgcolor=ft.Colors.GREY_100,
        border_radius=15
    )
)

ft.app(target=main)




