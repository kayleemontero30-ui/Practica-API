import sqlite3
import requests

conexion = sqlite3.connect("pokemon.db")
cursor = conexion.cursor()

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

lista_url = f"https://pokeapi.co/api/v2/pokemon?limit=1000"
response_lista = requests.get(lista_url)

if response_lista.status_code != 200:
    print("Error al pedir la lista de pokemon")
    exit()

lista_datos = response_lista.json()

for pokemon in lista_datos["results"]:
    pokemon_url = pokemon["url"]

    response = requests.get(pokemon_url)

    if response.status_code != 200:
        print("No se pudo coger:", pokemon["name"])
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
        print("Guardado:", nombre)
    else:
        print("Ya existia:", nombre)

conexion.commit()

cursor.execute("SELECT * FROM pokemon")
filas = cursor.fetchall()

print("\nPokemon guardados en la base de datos:")
for fila in filas:
    print(fila)

conexion.close()