from pokedex.Clients import pokeapi as f_pokapi
from pokedex.Utilities.utilities import get_fr_name
from pokedex.database import database_operation as db_ops
from pokedex.repositories import attack_repository, pokemon_repository
from pokedex.schemas.attacks import Attack
from pokedex.schemas.pokemon import Pokemon


class AttackNotFoundError(Exception):
    pass


def _build_attack(move_json) -> Attack:
    type_en = move_json["type"]["name"]
    type_row = db_ops.get_type_in_pkmn_type(type_en)   # traduction de la partie 1
    type_fr = type_row["name_fr"] if type_row else type_en

    return Attack(
        id=move_json["id"],
        name=move_json["name"],
        name_fr=get_fr_name(move_json["names"]),
        type=type_fr,
        power=move_json["power"],
        accuracy=move_json["accuracy"],
        pp=move_json["pp"],
    )


def get_abilities_from_pokemon_json(pokemon_json):
    abilities = []
    for entry in pokemon_json["abilities"]:
        url = entry["ability"]["url"]
        ability_id = int(url.rstrip("/").split("/")[-1])   #REGEX pour récuperer l'id 9
        abilities.append((ability_id, url, entry["is_hidden"], entry["slot"]))
    return abilities



def get_attacks_of_pokemon(number: int) -> list[Attack]:
    if pokemon_repository.get_pokemon_by_number(number) is None:
        from pokedex.Services.pokemon_service import PokemonNotFoundError
        raise PokemonNotFoundError(number)
    return attack_repository.get_attacks_of_pokemon(number)


def get_pokemons_with_attack(attack_id: int) -> list[Pokemon]:
    if not attack_repository.attack_exists(attack_id):
        raise AttackNotFoundError(attack_id)
    return attack_repository.get_pokemons_with_attack(attack_id)

