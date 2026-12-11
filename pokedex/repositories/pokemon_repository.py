import json
from pokedex.database.database import init_connection
from pokedex.schemas.pokemon import Pokemon


def get_pokemon_by_number(number: int) -> Pokemon | None:
    connection = init_connection()
    row = connection.execute(
        "SELECT * FROM pokemon WHERE number = ?", (number,)
    ).fetchone()
    connection.close()

    if row is None:
        return None

    return Pokemon(
        number=row["number"],
        name=row["name"],
        name_fr=row["name_fr"],
        types=json.loads(row["types"]),          # texte JSON -> liste
        image_url=row["image_url"],
        height=row["height"],
        weight=row["weight"],
        evolves_from_number=row["evolves_from_number"],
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