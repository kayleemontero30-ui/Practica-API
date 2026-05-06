import sqlite3
import requests

conexion = sqlite3.connect("pichu.db")
cursor = conexion.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS pichu (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    pokemon_id INTEGER,
    nombre TEXT NOT NULL,
    habilidades TEXT,
    tipos TEXT,
    peso INTEGER,
    altura INTEGER
)
""")

response = requests.get("https://pokeapi.co/api/v2/pokemon/pichu")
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
INSERT INTO pichu (
    pokemon_id,
    nombre,
    habilidades,
    tipos,
    peso,
    altura
)
VALUES (?, ?, ?, ?, ?, ?)
""", (pokemon_id, nombre, habilidades, tipos, peso, altura))

conexion.commit()

cursor.execute("SELECT * FROM pichu")
filas = cursor.fetchall()

for fila in filas:
    print(fila)

conexion.close()