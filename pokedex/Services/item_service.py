from pokedex.core.exceptions import ItemNotFoundError
from pokedex.schemas.items import Items
import pokedex.repositories.item_repository as item_repo
from pokedex.Clients import pokeapi as f_pokapi


def build_items_schemes(item_id : int) -> Items:
    item_properties = f_pokapi.get_item_properties(item_id)
    if item_properties is None:
        raise ItemNotFoundError(item_id)
    return Items(**item_properties)

def store_item(item_id : int) -> Items:
    item = build_items_schemes(item_id)
    item_repo.insert_item_in2_db(item)
    return item