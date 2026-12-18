from pokedex.schemas.items import Items
import pokedex.repositories.item_repository as item_repo
from pokedex.Clients import pokeapi as f_pokapi


def build_items_schemes(item_id : int) -> Items:
    item_properties = f_pokapi.get_item_properties(item_id)
    return Items(**item_properties)

def store_item(item_id : int):
    item_repo.insert_item_in2_db(build_items_schemes(item_id))