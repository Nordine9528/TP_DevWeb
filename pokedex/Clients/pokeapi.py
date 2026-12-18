import requests
from pokedex.Utilities.utilities import extract_pairs

_EN_TO_FR = {} #cache

def get_pokemon_from_api(pokemon_id: int):
    response = requests.get(f"https://pokeapi.co/api/v2/pokemon/{pokemon_id}")
    response_json = response.json()
    return response_json


def get_pokemon_fr_name(pokemon_id: int):
    response = requests.get(f"https://pokeapi.co/api/v2/pokemon-species/{pokemon_id}")
    response_json = response.json()
    name = None

    for i in range(len(response_json['names'])):
        if response_json['names'][i]['language']['name'] == "fr":
            name = response_json['names'][i]['name']
            break
        else:
            name = response_json['names']
    return name


def get_type_list_EN():
    response = requests.get("https://pokeapi.co/api/v2/type")
    response_json = response.json()
    type_list_en = []
    result = response_json['results']

    for i in range(len(result)):
        type_list_en.append(result[i]['name'])

    return type_list_en #liste de chaine de caractere


def get_type_list_FR(name_list_en: list [str]):
    en_2_fr = dict()

    for name in name_list_en:
        response = requests.get(f"https://pokeapi.co/api/v2/type/{name}")
        response_json = response.json()

        nom_fr = ""
        for translated_name in response_json['names']:
            if translated_name['language']['name'] == "fr":
                nom_fr = translated_name['name']
                break
        en_2_fr[name] = nom_fr

    return en_2_fr


def get_type_pokemon(pokemon_json):
    global _EN_TO_FR

    if not _EN_TO_FR:
        _EN_TO_FR = get_type_list_FR(get_type_list_EN())

    types_en = [t["type"]["name"] for t in pokemon_json["types"]]
    types_fr = [_EN_TO_FR.get(t, t) for t in types_en]

    type1 = types_fr[0]
    type2 = types_fr[1] if len(types_fr) > 1 else ""
    return type1, type2

def get_pre_evolution_pokemon(pokemon_id: int):
    response = requests.get(f"https://pokeapi.co/api/v2/pokemon-species/{pokemon_id}")
    response_json = response.json()

    pre_evl_pokemon_name = None
    pre_evl_pokemon_id = None

    if response_json['evolves_from_species']:
        pre_evl_pokemon_name = response_json['evolves_from_species']['name']
        pre_evl_pokemon_id = int(response_json['evolves_from_species']["url"].rstrip("/").split("/")[-1])

        if pre_evl_pokemon_id > 151:
            pre_evl_pokemon_name = None
            pre_evl_pokemon_id = None


    return pre_evl_pokemon_name, pre_evl_pokemon_id


def get_chaine_evolution(pokemon_id: int):
    r1 = requests.get(f"https://pokeapi.co/api/v2/pokemon-species/{pokemon_id}")
    r1_json = r1.json()
    chaine_url = r1_json["evolution_chain"]["url"]

    r2 = requests.get(chaine_url)
    r2_json = r2.json()

    chaine = r2_json["chain"]

    return extract_pairs(chaine)

def get_pokemon_ability_ids(pokemon_id: int) -> list[int]:
    response = requests.get(f"https://pokeapi.co/api/v2/pokemon/{pokemon_id}")
    response_json = response.json()

    return [
        int(move["move"]["url"].rstrip("/").split("/")[-1])
        for move in response_json["moves"]
    ]


def get_extract_specs_from_ability(ability_id: int):
    r = requests.get(f"https://pokeapi.co/api/v2/move/{ability_id}")
    data = r.json()

    return {
        "id": data["id"],
        "name": data["name"],
        "name_fr": next(n["name"] for n in data["names"] if n["language"]["name"] == "fr"),
        "type": data["type"]["name"],
        "power": data["power"],
        "accuracy": data["accuracy"],
        "pp": data["pp"],
    }

def get_item_properties(item_id: int):
    r = requests.get(f"https://pokeapi.co/api/v2/item/{item_id}")
    rjson =  r.json()
    prix_vente, prix_achat = 0, 0

    if r.status_code != 200:
        return None

    id = rjson["id"]
    name_en = rjson["name"]
    name_fr, *_ = [key["name"] for key in rjson["names"] if key["language"]["name"] == "fr" ]

    versions = [price["version_group"]["name"] for price in rjson["prices"]]

    if "red-blue" in versions:
        prix_vente, *_ = [price["sell_price"] for price in rjson["prices"] if price["version_group"]["name"] == "red-blue"]
        prix_achat, *_ = [price["purchase_price"] for price in rjson["prices"] if price["version_group"]["name"] == "red-blue"]


    if r.status_code==200:
        return {
            "id": id,
            "name": name_en,
            "name_fr": name_fr,
            "purchase_price": prix_achat or 0,
            "sell_price": prix_vente or 0,
        }

def get_gen1_ball_ids() -> list[int]:
    response = requests.get("https://pokeapi.co/api/v2/item-category/34/")
    rjson = response.json()

    ball_ids = []
    for item in rjson["items"]:
        ball = requests.get(item["url"]).json()
        gen, *_ = [g["generation"]["name"] for g in ball["game_indices"]]
        if "generation-i" in gen:
            ball_ids.append(ball["id"])

    return ball_ids
