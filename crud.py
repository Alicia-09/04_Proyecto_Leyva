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
        conexion.commit()

        print("✅ Base de datos lista")

    except Exception as e:

        print("❌ Error de conexión")
        print(e)

        return

# BUSCADOR
# *******************************************

    buscar = ft.TextField(
        label="Buscar matrícula o apellido",
        width=250
    )

    btn_buscar = ft.ElevatedButton(
        "Buscar",
        on_click=buscar_alumno
    )

    btn_consultar = ft.ElevatedButton(
        "Consultar Todos",
        on_click=consultar
    )

# BOTONES CRUD
# *******************************************

    btn_modificar = ft.ElevatedButton(
        "Modificar",
        on_click=actualizar
    )

    btn_eliminar = ft.ElevatedButton(
        "Eliminar",
        on_click=confirmar_eliminacion
    )    

    btn_limpiar = ft.ElevatedButton(
        "Limpiar",
        on_click=limpiar
    )

    btn_regresar = ft.ElevatedButton(
        "Regresar"
    )

    lista_datos = ft.Container(

        content=ft.Column(
            scroll=ft.ScrollMode.AUTO
        ),

        height=250,
        width=700,

        bgcolor=ft.Colors.WHITE,
        border_radius=10,

        padding=5
    )

    resultado = ft.Text()

    def consultar(e):

        lista_datos.content.controls.clear()

        cursor.execute("""

            SELECT
            matricula,
            nombres,
            apellido_paterno,
            especialidad

            FROM alumnos

            """)

        registros = cursor.fetchall()

    for mat, nom, ape, esp in registros:

        def seleccionar(e, mat=mat):

            cursor.execute("""

                SELECT *

                FROM alumnos

                WHERE matricula=%s

            """,(mat,))

            alumno = cursor.fetchone()

            matricula.value = alumno[0]
            apellido_paterno.value = alumno[1]
            apellido_materno.value = alumno[2]
            nombres.value = alumno[3]
            curp.value = alumno[4]
            especialidad.value = alumno[5]
            telefono.value = alumno[6]
            ciudad.value = alumno[7]
            estado.value = alumno[8]
            disciplina.value = alumno[9]
            foto.value = alumno[10]

            resultado.value = (
                f"Alumno seleccionado: {mat}"
            )

            resultado.color = "blue"

            page.update()

        lista_datos.content.controls.append(

            ft.ListTile(

                title=ft.Text(
                    f"{mat} - {nom} {ape}"
                ),

                subtitle=ft.Text(
                    esp
                ),

                on_click=seleccionar

            )

        )


    def buscar_alumno(e):

        lista_datos.content.controls.clear()

        dato = "%" + buscar.value + "%"

        cursor.execute("""

            SELECT
            matricula,
            nombres,
            apellido_paterno,
            especialidad

            FROM alumnos

            WHERE matricula LIKE %s

            OR apellido_paterno LIKE %s

        """,(dato,dato))

        registros = cursor.fetchall()

        for mat, nom, ape, esp in registros:

            lista_datos.content.controls.append(

                ft.ListTile(

                    title=ft.Text(
                         f"{mat} - {nom} {ape}"
                    ),

                     subtitle=ft.Text(esp)

            )

        )  

    page.update()


    def actualizar(e):

    # Validar selección
        if not matricula.value:

            resultado.value = "⚠️ Selecciona un alumno"
            resultado.color = "red"

            page.update()
            return

      # Validar formulario
        if not validar():

            page.update()
            return

    # Consulta UPDATE
        sql = """

            UPDATE alumnos

            SET

                apellido_paterno=%s,
                apellido_materno=%s,
                nombres=%s,
                curp=%s,
                especialidad=%s,
                telefono=%s,
                ciudad_origen=%s,
                estado=%s,
                disciplina=%s,
                foto=%s

            WHERE matricula=%s

        """

    # Valores actualización
        valores = (

            apellido_paterno.value,
            apellido_materno.value,
            nombres.value,
            curp.value.upper(),
            especialidad.value,
            telefono.value,
            ciudad.value,
            estado.value,
            disciplina.value,
            foto.value,

            matricula.value

        )

    # Ejecutar actualización
        cursor.execute(sql, valores)

    # Guardar cambios
        conexion.commit()

    # Mensaje
        resultado.value = "✏️ Alumno actualizado"
        resultado.color = "blue"

    # Actualizar lista
        consultar(None)

        page.update()



    page.update()
