import sqlite3


DB_NAME = "pokedex.db"

def init_connection():
    connection = sqlite3.connect(DB_NAME)
    connection.row_factory = sqlite3.Row
    return connection

def init_db():
    connection = init_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS pokemon (
            number INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            name_fr TEXT NOT NULL,
            types TEXT NOT NULL,
            image_url TEXT NOT NULL,
            height INTEGER NOT NULL,
            weight INTEGER NOT NULL,
            evolves_from_number INTEGER
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS pokemon_types (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            name_fr TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS pokemon_evolutions (
            from_number INTEGER NOT NULL,
            to_number INTEGER NOT NULL,
            PRIMARY KEY (from_number, to_number)
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS attacks (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            name_fr TEXT NOT NULL,
            type TEXT NOT NULL,
            power INTEGER,
            accuracy INTEGER,
            pp INTEGER
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS pokemon_attacks (
            pokemon_id INTEGER NOT NULL,
            attack_id INTEGER NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS balls(
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            name_fr TEXT NOT NULL,
            purchase_price INTEGER NOT NULL,
            sell_price INTEGER NOT NULL
        )
    """)

    connection.commit()
    connection.close()
    print("Base de données creee avec succes.")


