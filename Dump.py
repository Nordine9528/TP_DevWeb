import requests
import random


'''
for i in range (25):
    pokemon_id = random.randint(1,151)
    print(pokemon_id)
    url = f"http://127.0.0.1:8000/pokemons/{pokemon_id}/scan"
    r = requests.get(url)
    print(r.status_code)
'''
pokemon_id = int(input("Pokemon ID : "))
url = f"http://127.0.0.1:8000/pokemons/{pokemon_id}/evolutions"
r = requests.get(url)
print(r.json())
print(r.status_code)


''' 
print(f"Numero : {req_json['id']}")
print(f"Nom : {req_json['name']}")
print(f"Type 1 : {req_json['types'][0]['type']['name']}")
types = req_json['types']
print( types)


if (len(req_json['types'])<2):
    print("Pas de second type")
else :
    print(f"Type 2 : {req_json['types'][1]['type']['name']}")

print(f"Hauteur : {req_json['height']}")
print(f"Poids : {req_json['weight']}")
'''



