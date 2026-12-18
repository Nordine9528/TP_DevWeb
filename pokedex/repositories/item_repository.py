from pokedex.database.database import init_connection
from pokedex.schemas.items import Items

def insert_item_in2_db(item: Items):
    conn = init_connection()
    conn.execute(
        """
        INSERT OR IGNORE INTO Items (id, name, name_fr, purchase_price, sell_price)
        VALUES(?, ?, ?, ?, ?)
        """,
        (item.id, item.name_en, item.name_fr, item.prix_achat, item.prix_vente),
    )
    conn.commit()
    conn.close()