import requests
import random
import pytest
import json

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



def extract_caracs_from_ability(ability_id: int):
    resultat = []
    r = requests.get(f"https://pokeapi.com/api/v2/move/{ability_id}")
    res_json = r.json()
    name = res_json["name"]
    type = res_json["type"]
    precision = res_json["accuracy"]
    print(name, type, precision)
    return resultat


def test_detail_ability():
    id = 8
    caracs = ["ice-punch", "Poing Glace", "ice", 75, 100, 15]
    """
    caracs = ["nom anglais, nom fr, type, power, accuracy, pp]
    """
    assert extract_caracs_from_ability(id) == caracs