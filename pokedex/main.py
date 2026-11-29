from fastapi import FastAPI, HTTPException, Query
from typing import Annotated

from database import database, database_operation
from schemas.evolution import EvolutionNode
from schemas.pokemon import Pokemon
from schemas.SearchPkms_Params import SearchPokemonParams
from Services import pokemon_service



app = FastAPI()

database.init_db()
database_operation.init_types()


@app.get("/health")
def get_health():
    return {"status": "ok"}


@app.get("/pokemons/{number}/scan", response_model=Pokemon)
def scan_pokemon(number: int):
    try:
        return pokemon_service.scan_pokemon(number)
    except pokemon_service.PokemonAlreadyScannedError:
        raise HTTPException(status_code=409, detail="Pokémon déjà enregistré")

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
    except pokemon_service.PokemonNotFoundError:
        raise HTTPException(status_code=404, detail="Pokémon non trouvé")