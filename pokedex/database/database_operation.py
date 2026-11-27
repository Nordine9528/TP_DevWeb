from database.database import init_connection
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
    completion = 151 / nb_pokemon

    stats = {
        "Discovered": nb_pokemon,
        "Remaining": remaining,
        "Completion Percentage": completion,
    }
    return json.dumps(stats)

def stats_on_types():
    connection = init_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT COUNT() FROM pokemon")

