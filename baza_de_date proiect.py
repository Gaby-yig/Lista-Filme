# ============================================
# baza_de_date.py  —  ANA
# Legatura cu baza de date SQLite (fisierul filme.db)
# ============================================
import sqlite3

DB = "filme.db"


def conectare():
    """Deschide baza de date. row_factory ne lasa sa scriem film['titlu']."""
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    return con


def creeaza_tabel():
    """Creeaza tabelul 'filme' daca nu exista deja."""
    con = conectare()
    con.execute("""
        CREATE TABLE IF NOT EXISTS filme (
            id            INTEGER PRIMARY KEY AUTOINCREMENT,
            titlu         TEXT NOT NULL,
            an            INTEGER,
            vazut         INTEGER DEFAULT 0,      -- 0 = nevazut, 1 = vazut
            nota          INTEGER,                -- de la 1 la 5
            recenzie      TEXT,
            data_adaugare TEXT DEFAULT CURRENT_TIMESTAMP
        )
    """)
    con.commit()
    con.close()
