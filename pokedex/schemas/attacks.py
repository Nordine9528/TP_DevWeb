from pydantic import BaseModel


class Attack(BaseModel):
    id: int
    name: str
    name_fr: str
    type: str
    power: int | None = None
    accuracy: int | None = None
    pp: int | None = None