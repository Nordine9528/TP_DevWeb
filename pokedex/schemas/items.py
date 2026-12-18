from pydantic import BaseModel

class Items(BaseModel):
    id: int
    name_en: str
    name_fr: str
    prix_vente: int | None = None
    prix_achat: int | None = None