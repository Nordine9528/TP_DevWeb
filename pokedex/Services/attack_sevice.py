from pokedex.core.exceptions import PokemonNotFoundError, AttackNotFoundError

from pokedex.Clients import pokeapi as f_pokapi
from pokedex.repositories import attack_repository
from pokedex.schemas.attacks import Attack
from pokedex.schemas.pokemon import Pokemon
from pokedex.repositories import pokemon_repository



def build_attack_scheme(ability_id : int) -> Attack:
    attack_spec = f_pokapi.get_extract_specs_from_ability(ability_id)
    return Attack(**attack_spec)  #** clé du dict = clé du scheme


def _fetch_and_store_attacks(pokemon_id: int) -> None:
    """Récupère les attaques sur PokéAPI et remplit attacks + pokemon_attacks."""
    move_ids = f_pokapi.get_pokemon_ability_ids(pokemon_id)

    for move_id in move_ids:
        if not attack_repository.attack_exists(move_id):
            attack_repository.insert_attack(build_attack_scheme(move_id))

    attack_repository.insert_pokemon_attacks(pokemon_id, move_ids)


def get_pokemon_attacks(number: int) -> list[Attack]:
    if not pokemon_repository.pokemon_exist(number):
        raise PokemonNotFoundError(number)

    attacks = attack_repository.get_attacks_of_pokemon(number)
    if not attacks:
        _fetch_and_store_attacks(number)
        attacks = attack_repository.get_attacks_of_pokemon(number)

    return attacks


def scan_attacks_of_pokemon(number: int) -> None:
    move_ids = f_pokapi.get_pokemon_ability_ids(number)

    for move_id in move_ids:
        if not attack_repository.attack_exists(move_id):
            attack_repository.insert_attack(build_attack_scheme(move_id))

    attack_repository.insert_pokemon_attacks(number, move_ids)


def get_pokemons_with_attack(attack_id: int) -> list[Pokemon]:
    if not attack_repository.attack_exists(attack_id):
        raise AttackNotFoundError(attack_id)
    return attack_repository.get_pokemons_with_attack(attack_id)
