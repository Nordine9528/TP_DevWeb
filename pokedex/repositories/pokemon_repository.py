import json
from pokedex.database.database import init_connection
from pokedex.schemas.pokemon import Pokemon

def pokemon_exist(number: int):
    connection = init_connection()
    row = connection.execute(
        "SELECT * FROM pokemon WHERE number = ?", (number,)
    ).fetchone()
    connection.close()

    return None if row is None else row

def get_pokemon_by_number(number: int) -> Pokemon | None:
    pokemon_in_db = pokemon_exist(number)
    if pokemon_in_db is None:
        return None
    else:
        return Pokemon(
            number=pokemon_in_db["number"],
            name=pokemon_in_db["name"],
            name_fr=pokemon_in_db["name_fr"],
            types=json.loads(pokemon_in_db["types"]),          # texte JSON -> liste
            image_url=pokemon_in_db["image_url"],
            height=pokemon_in_db["height"],
            weight=pokemon_in_db["weight"],
            evolves_from_number=pokemon_in_db["evolves_from_number"],
        )


def insert_pokemon(pokemon: Pokemon):
    connection = init_connection()
    connection.execute(
        """
        INSERT INTO pokemon
            (number, name, name_fr, types, image_url, height, weight, evolves_from_number)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            pokemon.number,
            pokemon.name,
            pokemon.name_fr,
            json.dumps(pokemon.types, ensure_ascii=False),   # liste -> texte JSON
            pokemon.image_url,
            pokemon.height,
            pokemon.weight,
            pokemon.evolves_from_number,
        ),
    )
    connection.commit()
    connection.close()
    #return qlqchose print ou jsp


def insert_evolutions(pairs: list[tuple]):
    connection = init_connection()
    connection.executemany(
        "INSERT OR IGNORE INTO pokemon_evolutions (from_number, to_number) VALUES (?, ?)",
        pairs,
    )
    connection.commit()
    connection.close()

def get_all_pokemon() -> list[Pokemon] | None:
    connection = init_connection()
    rows = connection.execute("SELECT * FROM pokemon ORDER BY number").fetchall()
    connection.close()

    if rows is None:
        return None

    return [
        Pokemon(**{**dict(row), "types": json.loads(row["types"])})
        for row in rows
    ]