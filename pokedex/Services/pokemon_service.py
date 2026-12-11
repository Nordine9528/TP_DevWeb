from pokedex.Clients import pokeapi as f_pokapi
from pokedex.database import database_operation as db_ops
from pokedex.repositories import pokemon_repository
from pokedex.schemas.pokemon import Pokemon
from pokedex.schemas.evolution import EvolutionNode
from pokedex.Services import attack_sevice


class PokemonAlreadyScannedError(Exception):
    pass

class PokemonNotFoundError(Exception):
    pass

class TablePokemonIsEmptyError(Exception):
    pass

def scan_pokemon(pokemon_id: int) -> Pokemon:
    if pokemon_repository.get_pokemon_by_number(pokemon_id):
        raise PokemonAlreadyScannedError(pokemon_id)

    name_fr = f_pokapi.get_pokemon_fr_name(pokemon_id)
    r_json = f_pokapi.get_pokemon_from_api(pokemon_id)

    type1, type2 = f_pokapi.get_type_pokemon(r_json)
    pre_evl_name, pre_evl_id = f_pokapi.get_pre_evolution_pokemon(pokemon_id)

    types = [t for t in (type1, type2) if t != "None"]

    pokemon = Pokemon(
        number=r_json["id"],
        name=r_json["name"],
        name_fr=name_fr,
        types=types,
        image_url=r_json["sprites"]["front_default"],
        height=r_json["height"] * 10,
        weight=r_json["weight"] * 100,
        evolves_from_number=pre_evl_id,
    )


    pokemon_repository.insert_pokemon(pokemon)
    pairs = f_pokapi.get_chaine_evolution(pokemon_id)
    pokemon_repository.insert_evolutions(pairs)

    attack_sevice.scan_attacks_of_pokemon(pokemon.number, r_json)
    return pokemon

def get_premier_de_la_chaine(number: int) -> int | None:
    parent = db_ops.get_pre_evolution_number(number)
    while parent is not None:
        number = parent
        parent = db_ops.get_pre_evolution_number(number)
    return number


def construire_arbre_evolution(number: int) -> EvolutionNode:
    pokemon = pokemon_repository.get_pokemon_by_number(number)
    name = pokemon.name_fr if pokemon else "?"
    children = [construire_arbre_evolution(child) for child in db_ops.get_evolutions_directes_numbers(number)]
    evolution = EvolutionNode(number=number, name=name, evolutions=children)
    return evolution


def get_evolution_chain(number: int) -> EvolutionNode:
    if pokemon_repository.get_pokemon_by_number(number) is None:
        raise PokemonNotFoundError(number)
    arbre_evolution = construire_arbre_evolution(get_premier_de_la_chaine(number))
    return arbre_evolution


def get_pokemon_with_id(number: int) -> Pokemon | None:
    if number <= 151:
        pokemon = pokemon_repository.get_pokemon_by_number(number)
        return pokemon_repository.get_pokemon_by_number(number)
    else:
        raise PokemonNotFoundError(number)

def get_all_pokemon() -> list[Pokemon] | None:
    list_pokemon = pokemon_repository.get_all_pokemon()
    return list_pokemon

    if list_pokemon is None:
        raise TablePokemonIsEmptyError(list_pokemon)