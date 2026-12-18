import requests
import random
import pytest


API_TOKEN = "ENSEA2026"
HEADERS = {"Authorization": f"Bearer {API_TOKEN}"}

#lancer la commande find tests -name "*.py" | entr -s 'python -m pytest -s . '
# dans un terminal pour tester automatiquement

@pytest.mark.skip
def test_insert_random_pokemon():
    """
    Insertion de 25 pokémon aléatoires dans la database
    :return: dict {numéro d'itération: {"pokemon_id": ..., "status_code": ...}}
    """
    dict_id_and_status_code_4each_pokemon: dict[int, dict[str, int]] = {}
    for i in range(5):
        pokemon_id: int = random.randint(1, 151)
        url = f"http://127.0.0.1:8000/pokemons/{pokemon_id}/scan"
        r = requests.get(url, headers=HEADERS)

        dict_id_and_status_code_4each_pokemon[i] = {
            "pokemon_id": pokemon_id,
            "status_code": r.status_code,
        }

@pytest.mark.skip
def test_get_chain_evolution():
    """
    Affichage du json -> chaîne d'évolution d'un Id donnée
    :param pokemon_id: Id du pokemon
    :return: None
    """
    pokemon_id = int(random.randint(1, 151))
    url = f"http://127.0.0.1:8000/pokemons/{pokemon_id}/evolutions"
    r = requests.get(url, headers=HEADERS)
    print(f"Pokemon id: {pokemon_id}")
    print(r.json())


def fonction():
    master_ball_id = 2
    r = requests.get(f"https://pokeapi.co/api/v2/item/{master_ball_id}")
    rjson =  r.json()

    id = rjson["id"]
    name_en = rjson["name"]
    name_fr, *_ = [key["name"] for key in rjson["names"] if key["language"]["name"] == "fr" ]
    prix_vente, *_ = [price["sell_price"] for price in rjson["prices"] if price["version_group"]["name"] == "red-blue"]
    prix_achat, *_ = [price["purchase_price"] for price in rjson["prices"] if price["version_group"]["name"] == "red-blue"]

    result = {
        "id": id,
        "name_en": name_en,
        "name_fr": name_fr,
        "prix_vente": prix_vente,
        "prix_achat": prix_achat
    }

    if r.status_code==200:
        return result

    return {}


def test_py():
    result = {
        "id": 1,
        "name_en" : "master-ball",
        "name_fr" : "Master Ball",
        "prix_vente" : 0,
        "prix_achat" : None
    }
    assert fonction() == result