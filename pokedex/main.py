from fastapi import FastAPI, HTTPException
from typing import Optional

from database import database, database_operation
from schemas.pokemon import Pokemon
from Services import pokemon_service



app = FastAPI()

database.init_db()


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
def search_pokemon_on_criteria(name: Optional[str] = None, type: Optional[str] = None, min_height: Optional[int] = None,
    max_height: Optional[int] = None, min_weight: Optional[int] = None, max_weight: Optional[int] = None):
    return  database_operation.search_pokemon_on_criteria(name, type, min_height, max_height, min_weight, max_weight)

"""
A reformuler avec une class  des parametre de /search
///////////////////////

@app.get("/items/")
async def read_items(q: Annotated[NOM_DE_LA_CLASSE | None, Query()] = None):
    query_items = {"q": q}
    return query_items
"""