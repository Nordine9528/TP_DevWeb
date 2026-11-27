from pydantic import BaseModel
from typing import Optional

class SearchPokemonParams(BaseModel):
    name: Optional[str] = None
    type: Optional[str] = None
    min_height: Optional[int] = None
    max_height: Optional[int] = None
    min_weight: Optional[int] = None
    max_weight: Optional[int] = None