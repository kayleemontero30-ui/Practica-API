import sqlite3
conexion = sqlite3.connect("pokemon.db")    
cursor = conexion.cursor()

cursor.execute("""
UPDATE pokemon
SET peso = 40, altura = 3
WHERE pokemon_id = 132
""")
conexion.commit()