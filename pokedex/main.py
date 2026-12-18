from fastapi import FastAPI, HTTPException, Query, Depends, BackgroundTasks
from typing import Annotated
from fastapi.middleware.cors import CORSMiddleware

from .database import database, database_operation

from pokedex.schemas.evolution import EvolutionNode
from pokedex.schemas.pokemon import Pokemon
from pokedex.schemas.attacks import Attack
from pokedex.schemas.items import Items
from pokedex.schemas.SearchPkms_Params import SearchPokemonParams

from pokedex.Services import pokemon_service, attack_sevice, item_service
from pokedex.core.security import verify_token

from pokedex.core.exceptions import PokemonNotFoundError, AttackNotFoundError, PokemonAlreadyScannedError, ItemNotFoundError

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

database.init_db()
database_operation.init_types()


@app.get("/health")
def get_health():
    return {"status": "ok"}


@app.get("/pokemons/{number}/scan", response_model=Pokemon, dependencies=[Depends(verify_token)])
def scan_pokemon(number: int, background_tasks: BackgroundTasks):
    try:
        pokemon = pokemon_service.scan_pokemon(number)
    except PokemonAlreadyScannedError:
        raise HTTPException(status_code=409, detail="Pokemon deja enregistre")

    background_tasks.add_task(attack_sevice.scan_attacks_of_pokemon, number)
    return pokemon


@app.get("/stats")
def stats():
    return database_operation.stats_on_completion()


@app.get("/stats/types")
def stats_on_type():
    return database_operation.stats_on_type()


@app.get("/stats/records")
def stats_on_records():
    return database_operation.stats_on_pokemon()


@app.get("/search")
async def search_pokemon_route(params: Annotated[SearchPokemonParams, Query()]):
    return database_operation.search_pokemon_on_criteria(params)


@app.get("/pokemons/{number}/evolutions", response_model=EvolutionNode)
def get_evolutions(number: int):
    try:
        return pokemon_service.get_evolution_chain(number)
    except PokemonNotFoundError:
        raise HTTPException(status_code=404, detail="Pokemon non trouve")


@app.get("/pokemons", response_model=list[Pokemon])
def list_pokemon():
    return pokemon_service.get_all_pokemon()


@app.get("/pokemons/{number}", response_model=Pokemon)
def get_pokemon(number: int):
    pokemon = pokemon_service.get_pokemon_with_id(number)
    if pokemon is None:
        raise HTTPException(status_code=404, detail="Pokemon non ennregistre dans la DB")
    return pokemon


@app.get("/pokemons/{number}/attacks", response_model=list[Attack])
def read_pokemon_attacks(number: int):
    try:
        return attack_sevice.get_pokemon_attacks(number)
    except pokemon_service.PokemonNotFoundError:
        raise HTTPException(status_code=404, detail=f"Pokemon id={number} introuvable")


@app.get("/attacks/{attack_id}/pokemons", response_model=list[Pokemon])
def get_pokemons_with_attack(attack_id: int):
    try:
        return attack_sevice.get_pokemons_with_attack(attack_id)
    except AttackNotFoundError:
        raise HTTPException(status_code=404, detail="Attaque non trouvee")

@app.get("/item/{id}")
def get_balls(item_id : int):
    try:
        return item_service.store_item(item_id)
    except ItemNotFoundError:
        raise HTTPException(status_code=404, detail="Item non trouvable")

@app.get("/balls/scan", response_model=list[Items], dependencies=[Depends(verify_token)])
def scan_balls():
    return item_service.scan_balls()


@app.get("/balls", response_model=list[Items])
def list_balls():
    return item_service.get_all_balls()