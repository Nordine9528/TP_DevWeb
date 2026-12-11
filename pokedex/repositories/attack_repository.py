from pokedex.database.database import init_connection
from pokedex.schemas.attacks import Attack
from pokedex.schemas.pokemon import Pokemon
import json


def attack_exists(attack_id: int) -> bool:
    connection = init_connection()
    row = connection.execute("SELECT 1 FROM attacks WHERE id = ?", (attack_id,)).fetchone()
    connection.close()
    return row is not None


def insert_attack(attack: Attack):
    connection = init_connection()
    connection.execute(
        """
        INSERT OR IGNORE INTO attacks (id, name, name_fr, type, power, accuracy, pp)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
        (attack.id, attack.name, attack.name_fr, attack.type,
         attack.power, attack.accuracy, attack.pp),
    )
    connection.commit()
    connection.close()


def insert_pokemon_attacks(pokemon_id: int, attack_ids: list[int]):
    connection = init_connection()
    connection.executemany(
        """
        INSERT INTO pokemon_attacks (pokemon_id, attack_id)
        SELECT ?, ?
        WHERE NOT EXISTS (
            SELECT 1 FROM pokemon_attacks WHERE pokemon_id = ? AND attack_id = ?
        )
        """,
        [(pokemon_id, a, pokemon_id, a) for a in attack_ids],
    )
    connection.commit()
    connection.close()


def get_attacks_of_pokemon(number: int) -> list[Attack]:
    connection = init_connection()
    rows = connection.execute(
        """
        SELECT a.*
        FROM pokemon p
        JOIN pokemon_attacks pa ON pa.pokemon_id = p.number
        JOIN attacks a          ON a.id = pa.attack_id
        WHERE p.number = ?
        ORDER BY a.name_fr
        """,
        (number,),
    ).fetchall()
    connection.close()
    return [Attack(**dict(r)) for r in rows]


def get_pokemons_with_attack(attack_id: int) -> list[Pokemon]:
    connection = init_connection()
    rows = connection.execute(
        """
        SELECT p.*
        FROM pokemon_attacks pa
        JOIN pokemon p ON p.number = pa.pokemon_id
        WHERE pa.attack_id = ?
        ORDER BY p.number
        """,
        (attack_id,),
    ).fetchall()
    connection.close()
    return [Pokemon(**{**dict(r), "types": json.loads(r["types"])}) for r in rows]


def extract_attack_idfrom_ability(abilities_dict : dict):
    ability = abilities_dict["ability"]
    ability_url = ability["url"]
    ability_id = int(ability_url.rstrip("/").split("/")[-1])
    return ability_id





