import mysql.connector

conexion = mysql.connector.connect(
    user="root",
    password="",
    host="localhost",
    database="asigmatic"
)

cursor = conexion.cursor()

# Ejemplo: consultar estudiantes
cursor.execute("SELECT * FROM estudiantes")
for fila in cursor.fetchall():
    print(fila)

cursor.close()
conexion.close()