from pydantic import BaseModel

class Items(BaseModel):
    id: int
    name: str
    name_fr: str
    purchase_price: int = 0
    sell_price: int = 0