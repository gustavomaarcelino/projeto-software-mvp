
import sqlite3

from flask import current_app, g


def get_db() -> sqlite3.Connection:

    if "db" not in g:
        g.db = sqlite3.connect(current_app.config["DATABASE"])
        g.db.row_factory = sqlite3.Row

    return g.db


def close_db(exception: BaseException | None = None) -> None:
    

    db = g.pop("db", None)

    if db is not None:
        db.close()


def init_db() -> None:
    

    db = get_db()

    db.execute("""
        CREATE TABLE IF NOT EXISTS doacoes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            alimento TEXT NOT NULL,
            quantidade INTEGER NOT NULL CHECK (quantidade > 0),
            validade TEXT NOT NULL,
            doador TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'Disponível'
        )
    """)

    db.commit()
