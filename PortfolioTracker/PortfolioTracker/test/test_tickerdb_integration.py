# tests/test_tickerdb_integration.py
import sqlite3
import pytest
from ..api import Ticker, TickerDB

class DB:
    """Simple replacement DB class for integration test."""
    def __init__(self, conn):
        self.conn = conn
        self.cursor = conn.cursor()

    def insert(self, values):
        sql = """INSERT INTO portfolio 
                 (symbol, shares, cost, type, date_created, date_traded)
                 VALUES (?, ?, ?, ?, ?, ?)"""
        self.cursor.execute(sql, values)
        self.conn.commit()

    def read(self, id, columns, table):
        sql = f"SELECT {columns} FROM {table} WHERE id = ?"
        self.cursor.execute(sql, (id,))
        return self.cursor.fetchone()

    def read_all(self, symbol, table):
        sql = f"SELECT * FROM {table} WHERE symbol = ?"
        self.cursor.execute(sql, (symbol,))
        return self.cursor.fetchall()

    def update(self, id, columns, ticker, table):
        set_clause = ", ".join([f"{col} = ?" for col in columns])
        sql = f"UPDATE {table} SET {set_clause} WHERE id = ?"
        self.cursor.execute(sql, (*ticker, id))
        self.conn.commit()
        return True

    def delete(self, id, table):
        sql = f"DELETE FROM {table} WHERE id = ?"
        self.cursor.execute(sql, (id,))
        self.conn.commit()
        return True


@pytest.fixture
def real_tickerdb(sqlite_db):
    db = DB(sqlite_db)
    tdb = TickerDB()
    tdb._db = db
    return tdb


def test_integration_create_read_update_delete(real_tickerdb):
    # Create
    t = Ticker(symbol="MSFT", shares="20", cost="300")
    real_tickerdb.create(t)

    # Read all
    all_rows = real_tickerdb.list_all("MSFT")
    assert len(all_rows) == 1

    # Read by id
    row = real_tickerdb.read(1)
    assert row[0] == "MSFT" or "MSFT" in row

    # Edit
    cols = ("cost",)
    vals = ("310",)
    real_tickerdb.edit(1, cols, vals)

    updated = real_tickerdb.read(1)
    assert "310" in updated

    # Delete
    result = real_tickerdb.delete(1)
    assert result == "deleted"

    # Ensure row removed
    remaining = real_tickerdb.list_all("MSFT")
    assert remaining == []
