from pokedex.Clients.pokeapi import get_type_list_EN, get_type_list_FR
from pokedex.database.database import init_connection
from pokedex.schemas.SearchPkms_Params import SearchPokemonParams
from pokedex.Utilities.utilities import sql_query_build_for_search_pkm as util_query_builder


import sqlite3
import json
from collections import Counter



def clear_pokemon():
    connection = init_connection()
    cursor = connection.cursor()
    cursor.execute("DELETE FROM pokemon")
    connection.commit()
    connection.close()

def init_connection_db_show_tables():
    connection = sqlite3.connect("pokedex.db")
    cursor = connection.cursor()

    cursor.execute("SELECT name FROM sqlite_master WHERE type = 'table';")
    tables = cursor.fetchall()

    print([t[0] for t in tables])
    connection.close()


def get_type_in_pkmn_type(name: str):
    connection = init_connection()
    row = connection.execute(
        "SELECT * FROM pokemon_types WHERE name = ?", (name,)
    ).fetchone()
    connection.close()
    return dict(row) if row else None

def insert_types(types_dict: dict):
    connection = init_connection()

    connection.executemany(
        "INSERT OR IGNORE INTO pokemon_types (id, name, name_fr) VALUES (?, ?, ?)",
        [
            (i, en, fr)
            for i, (en, fr) in enumerate(types_dict.items(), start=1)
        ],
    )

    connection.commit()
    connection.close()

def count_types():
    connection = init_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT COUNT(*) FROM pokemon_types")
    nb_type_in_table = cursor.fetchone()[0]

    return nb_type_in_table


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


def search_pokemon_on_criteria(params : SearchPokemonParams):
    rows = []
    list_of_crit = []

    requete, list_of_crit = util_query_builder(params)

    connection = init_connection()
    connection.row_factory = sqlite3.Row
    cursor = connection.cursor()
    cursor.execute(requete, [c[1] for c in list_of_crit])

    for row in cursor.fetchall():
        rows.append(dict(row))

    connection.close()

    return rows

def init_types():
    if count_types() > 0:
        return
    types_en = get_type_list_EN()
    types_dict = get_type_list_FR(types_en)
    insert_types(types_dict)


def get_pre_evolution_number(number: int):
    connection = init_connection()
    row = connection.execute(
        "SELECT from_number FROM pokemon_evolutions WHERE to_number = ? LIMIT 1",
        (number,),
    ).fetchone()
    connection.close()
    return row["from_number"] if row else None


def get_evolutions_directes_numbers(number: int):
    connection = init_connection()
    rows = connection.execute(
        "SELECT to_number FROM pokemon_evolutions WHERE from_number = ? ORDER BY to_number",
        (number,),
    ).fetchall()
    connection.close()
    return [row["to_number"] for row in rows]