import flet as ft
from database import conectar

def consulta_view(page: ft.Page):

    try:
        conexion = conectar()
        cursor = conexion.cursor()
    except Exception as e:
        print("❌ Error de conexión:", e)
        return ft.View(
            route="/consulta",
            controls=[ft.Text("Error de conexión a la base de datos")]
        )
  # CONSTRUCCION DE LOS CAMPOS DE TEXTO
    # *******************************************

    matricula = ft.TextField(
        label="Matrícula",
        width=260,
        border_color="#C4B5FD",
        focused_border_color="#7C3AED",
        cursor_color="#7C3AED"
    )


    apellido_paterno = ft.TextField(
        label="Apellido Paterno",
        width=260,
        border_color="#C4B5FD",
        focused_border_color="#7C3AED",
        cursor_color="#7C3AED"
    )

    apellido_materno = ft.TextField(
        label="Apellido Materno",
        width=260,
        border_color="#C4B5FD",
        focused_border_color="#7C3AED",
        cursor_color="#7C3AED" 
    )

    nombres = ft.TextField(
        label="Nombre(s)",
        width=260,
        border_color="#C4B5FD",
        focused_border_color="#7C3AED",
        cursor_color="#7C3AED"
    )

    curp = ft.TextField(
        label="CURP",
        width=260,
        border_color="#C4B5FD",
        focused_border_color="#7C3AED",
        cursor_color="#7C3AED"
    )

    especialidad = ft.Dropdown(

        label="Especialidad",
       width=260,
       border_color="#C4B5FD",
       options=[
            ft.dropdown.Option("Programación"),
            ft.dropdown.Option("Secretariado Bilingue"),
            ft.dropdown.Option("Electrónica"),
            ft.dropdown.Option("Recursos Humanos"),
       ]

    )

    telefono = ft.TextField(
        label="Teléfono",
        width=260,
        border_color="#C4B5FD",
        focused_border_color="#7C3AED",
        cursor_color="#7C3AED"
    )

    ciudad = ft.TextField(
        label="Ciudad de Origen",
        width=250,
        border_color="#C4B5FD",
        focused_border_color="#7C3AED",
        cursor_color="#7C3AED"
    )
    

    estado = ft.Dropdown(
        width=250,
        label="Estado",
        border_color="#C4B5FD",
        options=[
            ft.dropdown.Option("Chihuahua"),
            ft.dropdown.Option("Sonora"),
            ft.dropdown.Option("Coahuila"),
            ft.dropdown.Option("Durango"),
            ft.dropdown.Option("Nuevo León")
        ]
    )

    disciplina = ft.Dropdown(

        width=260,
        label="Disciplina Deportiva",
        border_color="#C4B5FD",
        options=[
            ft.dropdown.Option("Fútbol"),
            ft.dropdown.Option("Basquetbol"),
            ft.dropdown.Option("Voleibol"),
            ft.dropdown.Option("Atletismo"),
            ft.dropdown.Option("Natación"),
            ft.dropdown.Option("Ninguno")

        ]
    )

    foto = ft.TextField(
       label="Ruta de Foto",
       width=260,
       border_color="#C4B5FD",
       focused_border_color="#7C3AED",
       cursor_color="#7C3AED"
    )

    busqueda = ft.TextField(
        label="Buscar matrícula o apellido",
        width=260,
        border_color="#C4B5FD",
        focused_border_color="#7C3AED",
        cursor_color="#7C3AED"
    )

    resultado = ft.Text()


    # CONTENEDOR PARA REGISTROS
    # *******************************************

    lista_datos = ft.Column(scroll=ft.ScrollMode.AUTO, height=200, spacing=10)
    dlg_confirm = ft.AlertDialog(
        title=ft.Text("Confirmar eliminación"),
         content=ft.Text("¿Seguro que deseas eliminar este alumno?"),
         actions=[]
    )

    page.overlay.append(dlg_confirm)

    # FUNCIÓN LIMPIAR
    # *******************************************

    def limpiar(e):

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


    def seleccionar(mat):

        cursor.execute(
            "SELECT * FROM alumnos WHERE matricula=%s",
            (mat,)
        )

        alumno = cursor.fetchone()

        matricula.value = alumno[0]
        matricula.read_only = True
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

        resultado.value = f"Alumno: {alumno[3]}"
        resultado.color = "blue"

        page.update()


    def crear_tarjeta(mat, nom, ap, esp, foto):

        return ft.Container(
            content=ft.Row(
                [
                    ft.CircleAvatar(
                        foreground_image_src=foto if foto else None,
                        content=ft.Text(nom[0] if nom else "?"),
                        radius=18
                    ),

                    ft.Column(
                        [
                            ft.Text(f"{nom} {ap}", weight="bold"),
                            ft.Text(esp, size=12, color="grey")
                        ],
                        spacing=2
                    )
                ]
            ),
            padding=10,
            border_radius=10,
            bgcolor=ft.Colors.WHITE,
            on_click=lambda e, m=mat: seleccionar(m)
        )
    

    # FUNCIÓN CONSULTAR
    # *******************************************

    def consultar(e=None):

        # Limpiar lista visual
        lista_datos.controls.clear()

        # Ejecutar consulta SQL
        cursor.execute("""

        SELECT
            matricula,
            nombres,
            apellido_paterno,
            especialidad,
            foto

        FROM alumnos

        """)

        # Obtener registros
        registros = cursor.fetchall()

        # Recorrer registros
        for mat, nom, ap, esp, foto in registros:

            # Función para seleccionar registros
            lista_datos.controls.append(
                crear_tarjeta(mat, nom, ap, esp, foto)
            )
        # Actualizar interfaz
        page.update()

    def buscar(e):

        valor = busqueda.value

        if not valor:
            consultar()
            return

        cursor.execute("""
            SELECT matricula, nombres, apellido_paterno, especialidad, foto
            FROM alumnos
            WHERE matricula LIKE %s
            OR apellido_paterno LIKE %s
        """, (
            f"%{valor}%",
            f"%{valor}%"
        ))

        registros = cursor.fetchall()

        lista_datos.controls.clear()

        for mat, nom, ap, esp, foto_val in registros:
            lista_datos.controls.append(
                crear_tarjeta(mat, nom, ap, esp, foto_val)
            )

        page.update()
    


    # FUNCIÓN ACTUALIZAR
    # *******************************************

    def actualizar(e):

        # Validar selección
        if not matricula.value:

            resultado.value = "⚠️ Selecciona un alumno"
            resultado.color = "red"

            page.update()
            return

        # Consulta UPDATE
        sql = """

            UPDATE alumnos SET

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
            curp.value,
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

    # FUNCIÓN ELIMINAR
    # *******************************************

    def eliminar(mat):

        cursor.execute(
            "DELETE FROM alumnos WHERE matricula=%s",
            (mat,)
        )


        # Guardar cambios
        conexion.commit()

        # Verificar eliminación
        if cursor.rowcount > 0:

            resultado.value = "🗑️ Alumno eliminado"
            resultado.color = "red"

            limpiar(None)
            consultar(None)

        else:

            resultado.value = "⚠️ Alumno no encontrado"
            resultado.color = "orange"
        
        cerrar_dialogo()
        page.update()

    def confirmar_eliminar(e):

        mat = matricula.value  # 👈 tomas el valor aquí

        if not mat:
            resultado.value = "⚠️ Selecciona un alumno"
            resultado.color = "red"
            page.update()
            return

        dlg_confirm.actions = [
            ft.TextButton("Cancelar", on_click=lambda e: cerrar_dialogo()),
            ft.TextButton("Eliminar", on_click=lambda e: eliminar(mat))
        ]

        dlg_confirm.open = True
        page.update()
    
    def cerrar_dialogo():
        dlg_confirm.open = False
        page.update()

    # FUNCIÓN SALIR
    # *******************************************

    def salir(e):
        # Cerrar cursor
        cursor.close()
        # Cerrar conexión MySQL
        conexion.close()
        # Cerrar aplicación
        page.close()

    # CONTRUCCION DE BOTONES
    # *******************************************

    btn_regresar = ft.ElevatedButton(

        "Registrar Alumno",
        on_click=lambda e: page.go("/alumnos"),
        width=180,
        bgcolor="#7C3AED",
        color="white"
    )

    btn_consultar = ft.ElevatedButton(

        "Consultar",
        on_click=consultar,
        width=110,
        bgcolor="#7C3AED",
        color="white"
    )

    btn_actualizar = ft.ElevatedButton(

        "Actualizar",
        on_click=actualizar,
        width=115,
        bgcolor="#10B981",
        color="white"
    )

    btn_eliminar = ft.ElevatedButton(

        "Eliminar",
        on_click=confirmar_eliminar,
        width=105,
        bgcolor="#EF4444",
        color="white"
    )

    btn_limpiar = ft.ElevatedButton(

        "Limpiar",
        on_click=limpiar,
        width=100,
        bgcolor="#F59E0B",
        color="white"
    )

    btn_salir = ft.ElevatedButton(

        "Salir",
        on_click=salir,
        width=100,
        bgcolor="#64748B",
        color="white"
    )

    # FILAS PARA LA UBICACION DEL MENU DE BOTONES
    # *******************************************

    fila1 = ft.Row(
        [
            btn_regresar,
            btn_consultar,
            btn_actualizar
        ],
        alignment=ft.MainAxisAlignment.CENTER 
    )
    fila2 = ft.Row(
        [
            btn_eliminar,
            btn_limpiar,
            btn_salir
        ],
        alignment=ft.MainAxisAlignment.CENTER 
    )

    # INTERFAZ PRINCIPAL (FORMULARIO)
    # *******************************************

    consultar()

    return ft.View(
    route="/consulta",
    bgcolor="#EDE9FE",
    controls=[
        ft.Container(
            expand=True,
            alignment=ft.Alignment.CENTER,
            content=ft.Column(
                [
                    ft.Text(
                        "CONSULTA DE ALUMNOS",
                        size=22,
                        weight="bold",
                        color="#5B21B6"
                    ),

                    ft.Row(
                        [
                            busqueda,
                            ft.ElevatedButton(
                                "Buscar",
                                on_click=buscar,
                                bgcolor="#7C3AED",
                                color="white"
                            ),
                            ft.ElevatedButton(
                                "Consultar",
                                on_click=consultar,
                                bgcolor="#7C3AED",
                                color="white"
                            )
                        ],
                        alignment=ft.MainAxisAlignment.CENTER
                    ),

                    ft.Row(
                        [
                            # diseño formulario izquierdo
                            ft.Container(
                                content=ft.Column(
                                    [
                                        ft.Text(
                                            "FORMULARIO",
                                            size=18,
                                            weight="bold",
                                            color="#5B21B6"
                                        ),

                                        ft.Row([matricula, apellido_paterno],
                                            alignment=ft.MainAxisAlignment.CENTER),

                                        ft.Row([apellido_materno, nombres],
                                            alignment=ft.MainAxisAlignment.CENTER),

                                        ft.Row([curp, especialidad],
                                            alignment=ft.MainAxisAlignment.CENTER),

                                        ft.Row([telefono, ciudad],
                                            alignment=ft.MainAxisAlignment.CENTER),

                                        ft.Row([estado, disciplina],
                                            alignment=ft.MainAxisAlignment.CENTER),

                                        ft.Row([foto],
                                            alignment=ft.MainAxisAlignment.CENTER),

                                        fila1,
                                        fila2
                                    ],
                                    spacing=12,
                                    horizontal_alignment=ft.CrossAxisAlignment.CENTER
                                ),
                                width=600,
                                bgcolor="#FFFFFF",
                                padding=20,
                                border_radius=15,
                                shadow=ft.BoxShadow(
                                    blur_radius=20,
                                    spread_radius=2,
                                    color="#00000030"
                                )
                            ),

                            # diseño registro alumnos derecha
                            ft.Container(
                                content=ft.Column(
                                    [
                                        ft.Text(
                                            "ALUMNOS",
                                            size=18,
                                            weight="bold",
                                            color="#5B21B6"
                                        ),
                                        lista_datos
                                    ],
                                    spacing=10,
                                    scroll=ft.ScrollMode.AUTO
                                ),
                                width=500,
                                height=500,
                                bgcolor="#FFFFFF",
                                padding=20,
                                border_radius=15,
                                shadow=ft.BoxShadow(
                                    blur_radius=20,
                                    spread_radius=2,
                                    color="#00000030"
                                )
                            )
                        ],
                        alignment=ft.MainAxisAlignment.CENTER,
                        spacing=30
                    ),

                    resultado
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=20
            ),
            padding=20
        )
    ]
)