import sqlite3
from contextlib import closing

from app.config import BASE

DB = BASE.parent / "site.db"


def query(sql, values=()):
    with closing(sqlite3.connect(DB)) as con, con:
        con.row_factory = sqlite3.Row
        return con.execute(sql, values).fetchall()


def setup():
    query("""CREATE TABLE IF NOT EXISTS releases (
        id INTEGER PRIMARY KEY, repo TEXT, version TEXT, date TEXT,
        UNIQUE (repo, version))""")
    query("""CREATE TABLE IF NOT EXISTS messages (
        id INTEGER PRIMARY KEY, email TEXT, body TEXT)""")
