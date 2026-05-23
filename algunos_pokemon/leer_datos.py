import sqlite3
conexion = sqlite3.connect("pokemon.db")
cursor = conexion.cursor()

cursor.execute("""
SELECT * FROM pokemon
""")
resultados = cursor.fetchall()
for fila in resultados:
    print(fila)