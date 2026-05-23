import sqlite3
import requests
import os

pokemons = ["pichu", "eevee", "charmander", "torchic", "pancham", "greninja", "squirtle"]

conexion = sqlite3.connect("pokemon.db")
cursor = conexion.cursor()

print("Base de datos usada:")
print(os.path.abspath("pokemon.db"))

cursor.execute("""
CREATE TABLE IF NOT EXISTS pokemon (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    pokemon_id INTEGER NOT NULL UNIQUE,
    nombre TEXT NOT NULL,
    habilidades TEXT,
    tipos TEXT,
    peso INTEGER,
    altura INTEGER
)
""")

for pokemon in pokemons:
    response = requests.get(f"https://pokeapi.co/api/v2/pokemon/{pokemon}")

    if response.status_code != 200:
        print(f"No se encontro: {pokemon}")
        continue

    datos = response.json()

    nombre = datos["name"]
    pokemon_id = datos["id"]
    peso = datos["weight"]
    altura = datos["height"]

    tipos_list = []
    for tipo in datos["types"]:
        tipos_list.append(tipo["type"]["name"])
    tipos = ", ".join(tipos_list)

    habilidades_list = []
    for habilidad in datos["abilities"]:
        habilidades_list.append(habilidad["ability"]["name"])
    habilidades = ", ".join(habilidades_list)

    cursor.execute("""
    INSERT OR IGNORE INTO pokemon (
        pokemon_id,
        nombre,
        habilidades,
        tipos,
        peso,
        altura
    )
    VALUES (?, ?, ?, ?, ?, ?)
    """, (pokemon_id, nombre, habilidades, tipos, peso, altura))

    if cursor.rowcount == 1:
        print(f"Insertado en la base de datos: {nombre}")
    else:
        print(f"No insertado porque ya existia: {nombre}")

conexion.commit()

print("\nDatos guardados en la tabla:")
cursor.execute("SELECT * FROM pokemon")
filas = cursor.fetchall()

for fila in filas:
    print(fila)

conexion.close()