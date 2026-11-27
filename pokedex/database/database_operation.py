import database
import sqlite3
from database.database import init_connection
from collections import Counter
import json

def clear_pokemon():
    connection = init_connection()
    cursor = connection.cursor()
    cursor.execute("DELETE FROM pokemon")
    connection.commit()
    connection.close()

def get_type_in_pkmn_type(name: str):
    connection = init_connection()
    row = connection.execute(
        "SELECT * FROM pokemon_types WHERE name = ?", (name,)
    ).fetchone()
    connection.close()
    return dict(row) if row else None

def insert_types(list_type_fr : str, list_type_en: str):
    #Possibilité de faire une fonction iterable sur une list de tuple (feu : fire)
    connection = init_connection()

    connection.executemany(
        "INSERT OR IGNORE INTO pokemon_types (id, name, name_fr) VALUES (?, ?, ?)",
        [(i, en, fr) for i, (en, fr) in enumerate(zip(list_type_en, list_type_fr))],
    )

    connection.commit()
    connection.close()

def stats_on_completion():
    connection = init_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT COUNT(*) FROM pokemon")

    nb_pokemon = cursor.fetchone()[0]
    remaining = 151 - nb_pokemon
    completion = f"{round((nb_pokemon/151)*100,3)}%"

    stats = {
        "Discovered": nb_pokemon,
        "Remaining": remaining,
        "Completion Percentage": completion,
    }
    return stats

def stats_on_type():
    connection = init_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT types FROM pokemon")

    compteur = Counter()
    for (types_json,) in cursor.fetchall():
        for t in json.loads(types_json):
            if t:  # ignore les chaînes vides
                compteur[t] += 1

    connection.close()
    print(dict(compteur))
    return dict(compteur)


def stats_on_pokemon():
    connection = init_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT number, name_fr, height
        FROM pokemon
        ORDER BY height DESC
        LIMIT 1
        """)
    tallest = cursor.fetchone()

    cursor.execute("""
        SELECT number, name_fr, weight
        FROM pokemon
        ORDER BY weight DESC
        LIMIT 1
    """)
    heaviest = cursor.fetchone()

    cursor.execute("""
        SELECT number, name_fr
        FROM pokemon
        ORDER BY number DESC
        LIMIT 1
    """)
    highest = cursor.fetchone()

    connection.close()

    x={
        "tallest":
        {
            "number": tallest[0], "name_fr": tallest[1], "height": tallest[2]
        },
        "heaviest":
        {
            "number": heaviest[0], "name_fr": heaviest[1], "weight": heaviest[2]
        },
        "highest_number":
        {
            "number": highest[0], "name_fr": highest[1]
        },
    }
    return x


def search_pokemon_on_criteria(name, type, min_height, max_height, min_weight, max_weight):
    list_of_critere_tuples = []
    rows = []

    if name:
        critere_name = ("name_fr LIKE ?", f"%{name}%")
        list_of_critere_tuples.append(critere_name)
    if type:
        critere_type = (
            "EXISTS (SELECT 1 FROM json_each(pokemon.types) WHERE value = ? COLLATE NOCASE)",#collate on ignore le uppercase ou lower
            type
        )
        list_of_critere_tuples.append(critere_type)

    if min_height is not None:
        critere_height_min = ("height >= ?", min_height)
        list_of_critere_tuples.append(critere_height_min)
    if max_height is not None:
        critere_height_max = ("height <= ?", max_height)
        list_of_critere_tuples.append(critere_height_max)

    if min_weight is not None:
        critere_weight_min = ("weight >= ?", min_weight*1000)
        list_of_critere_tuples.append(critere_weight_min)
    if max_weight is not None:
        critere_weight_max = ("weight <= ?", max_weight*1000)
        list_of_critere_tuples.append(critere_weight_max)

    requete = "SELECT * FROM pokemon"
    if list_of_critere_tuples:
        requete += " WHERE " + " AND ".join(c[0] for c in list_of_critere_tuples)
    requete += " ORDER BY number"
    print(requete, [c[1] for c in list_of_critere_tuples])

    connection = init_connection()
    connection.row_factory = sqlite3.Row
    cursor = connection.cursor()
    cursor.execute(requete, [c[1] for c in list_of_critere_tuples])

    for row in cursor.fetchall():
        rows.append(dict(row))
        print(row)
        print("bonjour je suis la")

    connection.close()

    return rows
