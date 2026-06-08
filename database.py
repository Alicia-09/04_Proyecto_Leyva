import mysql.connector

def conectar():

    conexion = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="escuela",
        port=3307
    )

    cursor = conexion.cursor()

    # ⚠️ IMPORTANTE: crear BD no aquí normalmente, pero lo dejamos simple

    cursor.execute("CREATE DATABASE IF NOT EXISTS escuela")
    cursor.execute("USE escuela")

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS usuarios(
            id INT AUTO_INCREMENT PRIMARY KEY,
            usuario VARCHAR(50) UNIQUE,
            password VARCHAR(255)
        )
    """)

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

    # 🔥 IMPORTANTE: solo regresa conexión
    return conexion