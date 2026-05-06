import sqlite3
conexion = sqlite3.connect("pokemon.db")
cursor = conexion.cursor()

cursor.execute("""
INSERT OR IGNORE INTO pokemon (
    pokemon_id,
    nombre,
    habilidades,
    tipos,
    peso,
    altura
)
VALUES (132, Ditto, "Limber, Stance Change", "Normal", 40, 3)
""")
conexion.commit()