from pydantic import BaseModel

class EvolutionNode(BaseModel):
    number: int
    name: str
    evolutions: list["EvolutionNode"] = []