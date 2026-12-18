from pokedex.database.database import init_connection
from pokedex.schemas.items import Items

def insert_item_in2_db(item: Items):
    conn = init_connection()
    conn.execute(
        """
        INSERT OR IGNORE INTO Items (id, name, name_fr, purchase_price, sell_price)
        VALUES(?, ?, ?, ?, ?)
        """,
        (item.id, item.name, item.name_fr, item.purchase_price, item.sell_price),
    )
    conn.commit()
    conn.close()

def get_all_balls() -> list[Items]:
    conn = init_connection()
    rows = conn.execute("SELECT * FROM Items ORDER BY id").fetchall()
    conn.close()
    return [Items(**dict(r)) for r in rows]